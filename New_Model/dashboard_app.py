from flask import Flask, render_template, request, jsonify, redirect, url_for
import pandas as pd
import numpy as np
import json
import os
import sys
from datetime import datetime
from werkzeug.utils import secure_filename
import xml.etree.ElementTree as ET

sys.path.append('src')
from preprocessing.feature_engineering import BehavioralFeatureExtractor
from models.isolation_forest_model import IsolationForestDetector
from models.lstm_autoencoder import LSTMAutoencoder
from models.ensemble_model import EnsembleRiskScorer

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'data/uploads'
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB max
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs('data/feedback', exist_ok=True)

# Load models
if_model = IsolationForestDetector()
lstm_model = LSTMAutoencoder()
ensemble = EnsembleRiskScorer()

try:
    if_model.load('models/isolation_forest.pkl')
    lstm_model.load('models/lstm_autoencoder')
    print("[OK] Models loaded")
except:
    print("[WARNING] Models not found. Run train_pipeline.py first")

# Load feedback data
FEEDBACK_FILE = 'data/feedback/admin_feedback.json'
def load_feedback():
    if os.path.exists(FEEDBACK_FILE):
        with open(FEEDBACK_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_feedback(feedback_data):
    with open(FEEDBACK_FILE, 'w') as f:
        json.dump(feedback_data, f, indent=2)

@app.route('/')
def dashboard():
    """Main dashboard"""
    try:
        df = pd.read_csv('data/processed/risk_assessment.csv')
        stats = {
            'total': len(df),
            'high_risk': len(df[df['RiskLevel'].isin(['High', 'Critical'])]),
            'medium_risk': len(df[df['RiskLevel'] == 'Medium']),
            'low_risk': len(df[df['RiskLevel'] == 'Low'])
        }
        return render_template('dashboard.html', stats=stats)
    except:
        return render_template('dashboard.html', stats={'total': 0, 'high_risk': 0, 'medium_risk': 0, 'low_risk': 0})

@app.route('/api/threats')
def get_threats():
    """Get threat data with pagination and search"""
    try:
        df = pd.read_csv('data/processed/risk_assessment.csv')
        feedback = load_feedback()
        
        # Add feedback to dataframe
        df['AdminFeedback'] = df.apply(lambda row: feedback.get(f"{row['EmployeeID']}_{row['Date']}", 'Pending'), axis=1)
        
        # Search filter
        search = request.args.get('search', '').strip()
        if search:
            df = df[df['EmployeeID'].str.contains(search, case=False, na=False)]
        
        # Pagination
        page = int(request.args.get('page', 1))
        per_page = int(request.args.get('per_page', 20))
        start = (page - 1) * per_page
        end = start + per_page
        
        total = len(df)
        df_page = df.sort_values('AnomalyScore', ascending=False).iloc[start:end]
        
        threats = df_page.to_dict('records')
        
        return jsonify({
            'threats': threats,
            'total': total,
            'page': page,
            'per_page': per_page,
            'total_pages': (total + per_page - 1) // per_page
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/threat_details/<employee_id>/<date>')
def threat_details(employee_id, date):
    """Get detailed threat explanation"""
    try:
        df = pd.read_csv('data/processed/risk_assessment.csv')
        threat = df[(df['EmployeeID'] == employee_id) & (df['Date'] == date)]
        
        if len(threat) == 0:
            return jsonify({'error': 'Threat not found'}), 404
        
        threat = threat.iloc[0]
        
        # Generate explanation
        reasons = []
        if threat['FailedLoginAttempts'] > 3:
            reasons.append(f"Multiple failed login attempts ({int(threat['FailedLoginAttempts'])})")
        if threat['USBUsageCount'] > 5:
            reasons.append(f"Excessive USB usage ({int(threat['USBUsageCount'])} times)")
        if threat['OffHoursActivity'] > 10:
            reasons.append(f"High off-hours activity ({int(threat['OffHoursActivity'])} events)")
        if threat['DataTransferSize'] > 10**9:
            reasons.append(f"Large data transfer ({threat['DataTransferSize']/10**9:.2f} GB)")
        if threat['PrivilegeEscalations'] > 0:
            reasons.append(f"Privilege escalation attempts ({int(threat['PrivilegeEscalations'])})")
        if threat['ForeignIPConnections'] > 3:
            reasons.append(f"Multiple foreign IP connections ({int(threat['ForeignIPConnections'])})")
        
        if not reasons:
            reasons.append("Unusual behavioral pattern detected by ML models")
        
        details = {
            'employee_id': employee_id,
            'date': date,
            'anomaly_score': float(threat['AnomalyScore']),
            'risk_level': threat['RiskLevel'],
            'reasons': reasons,
            'metrics': {
                'Failed Logins': int(threat['FailedLoginAttempts']),
                'USB Usage': int(threat['USBUsageCount']),
                'Off-Hours Events': int(threat['OffHoursActivity']),
                'Data Transfer (GB)': round(threat['DataTransferSize']/10**9, 2),
                'Files Accessed': int(threat['AccessedFiles']),
                'Network Activity (MB)': round(threat['NetworkActivityVolume']/10**6, 2),
                'Privilege Escalations': int(threat['PrivilegeEscalations']),
                'Foreign IPs': int(threat['ForeignIPConnections'])
            }
        }
        
        return jsonify(details)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/feedback', methods=['POST'])
def submit_feedback():
    """Submit admin feedback"""
    try:
        data = request.json
        employee_id = data['employee_id']
        date = data['date']
        feedback_type = data['feedback']  # 'Malicious' or 'Negligent'
        
        feedback_data = load_feedback()
        key = f"{employee_id}_{date}"
        feedback_data[key] = {
            'type': feedback_type,
            'timestamp': datetime.now().isoformat(),
            'admin': 'admin'
        }
        save_feedback(feedback_data)
        
        return jsonify({'success': True, 'message': 'Feedback saved'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/upload', methods=['POST'])
def upload_file():
    """Upload and analyze file (CSV, JSON, XML)"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Parse file based on extension
        ext = filename.rsplit('.', 1)[1].lower()
        
        if ext == 'csv':
            df = pd.read_csv(filepath)
        elif ext == 'json':
            df = pd.read_json(filepath)
        elif ext == 'xml':
            tree = ET.parse(filepath)
            root = tree.getroot()
            data = []
            for record in root:
                row = {child.tag: child.text for child in record}
                data.append(row)
            df = pd.DataFrame(data)
        else:
            return jsonify({'error': 'Unsupported format. Use CSV, JSON, or XML'}), 400
        
        # Extract features and analyze
        extractor = BehavioralFeatureExtractor()
        features_df = extractor.extract_features(df)
        X = features_df[extractor.feature_columns].fillna(0).values
        
        # Get predictions
        if_scores = if_model.get_anomaly_scores(X)
        lstm_scores = lstm_model.get_anomaly_scores(X)
        
        if len(lstm_scores) < len(if_scores):
            lstm_scores = np.pad(lstm_scores, (0, len(if_scores) - len(lstm_scores)), mode='edge')
        
        ensemble_scores = ensemble.compute_ensemble_score(if_scores, lstm_scores)
        risk_levels = ensemble.classify_risk(ensemble_scores)
        
        features_df['AnomalyScore'] = ensemble_scores
        features_df['RiskLevel'] = risk_levels
        
        # Save results
        result_file = f"data/processed/analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        features_df.to_csv(result_file, index=False)
        
        # Update main risk assessment
        features_df.to_csv('data/processed/risk_assessment.csv', index=False)
        
        return jsonify({
            'success': True,
            'message': 'File analyzed successfully',
            'total_records': len(features_df),
            'high_risk': risk_levels.count('High') + risk_levels.count('Critical'),
            'result_file': result_file
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/alerts')
def get_alerts():
    """Get real-time alerts for high-risk threats"""
    try:
        df = pd.read_csv('data/processed/risk_assessment.csv')
        alerts = df[df['RiskLevel'].isin(['High', 'Critical'])].sort_values('AnomalyScore', ascending=False)
        
        feedback = load_feedback()
        
        alert_list = []
        for _, row in alerts.iterrows():
            key = f"{row['EmployeeID']}_{row['Date']}"
            alert_list.append({
                'employee_id': row['EmployeeID'],
                'date': row['Date'],
                'score': float(row['AnomalyScore']),
                'level': row['RiskLevel'],
                'feedback': feedback.get(key, {}).get('type', 'Pending')
            })
        
        return jsonify({'alerts': alert_list})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
