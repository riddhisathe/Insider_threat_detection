from flask import Flask, request, jsonify
import pandas as pd
import numpy as np
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from preprocessing.feature_engineering import BehavioralFeatureExtractor
from models.isolation_forest_model import IsolationForestDetector
from models.lstm_autoencoder import LSTMAutoencoder
from models.ensemble_model import EnsembleRiskScorer

app = Flask(__name__)

# Load models
if_model = IsolationForestDetector()
lstm_model = LSTMAutoencoder()
ensemble = EnsembleRiskScorer()

try:
    if_model.load('../../models/isolation_forest.pkl')
    lstm_model.load('../../models/lstm_autoencoder')
    print("✅ Models loaded successfully")
except:
    print("⚠️ Models not found. Run train_pipeline.py first.")

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'service': 'insider-threat-detection'})

@app.route('/upload_logs', methods=['POST'])
def upload_logs():
    """Upload and store organization logs"""
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    org_id = request.form.get('organization_id', 'default')
    
    # Save uploaded file
    filepath = f'../../data/raw/{org_id}_logs.csv'
    file.save(filepath)
    
    return jsonify({
        'message': 'Logs uploaded successfully',
        'organization_id': org_id,
        'filepath': filepath
    })

@app.route('/analyze_logs', methods=['POST'])
def analyze_logs():
    """Analyze logs and return risk assessment"""
    data = request.json
    org_id = data.get('organization_id', 'default')
    filepath = f'../../data/raw/{org_id}_logs.csv'
    
    if not os.path.exists(filepath):
        return jsonify({'error': 'No logs found for this organization'}), 404
    
    # Extract features
    extractor = BehavioralFeatureExtractor()
    raw_df = pd.read_csv(filepath)
    features_df = extractor.extract_features(raw_df)
    X = features_df[extractor.feature_columns].fillna(0).values
    
    # Get predictions
    if_scores = if_model.get_anomaly_scores(X)
    lstm_scores = lstm_model.get_anomaly_scores(X)
    
    if len(lstm_scores) < len(if_scores):
        lstm_scores = np.pad(lstm_scores, (0, len(if_scores) - len(lstm_scores)), mode='edge')
    
    ensemble_scores = ensemble.compute_ensemble_score(if_scores, lstm_scores)
    risk_levels = ensemble.classify_risk(ensemble_scores)
    
    # Prepare results
    features_df['AnomalyScore'] = ensemble_scores
    features_df['RiskLevel'] = risk_levels
    
    results = features_df[['EmployeeID', 'Date', 'AnomalyScore', 'RiskLevel']].to_dict('records')
    
    return jsonify({
        'organization_id': org_id,
        'total_records': len(results),
        'high_risk_count': risk_levels.count('Critical') + risk_levels.count('High'),
        'results': results
    })

@app.route('/get_alerts', methods=['GET'])
def get_alerts():
    """Get high-risk alerts"""
    org_id = request.args.get('organization_id', 'default')
    threshold = float(request.args.get('threshold', 0.5))
    
    # Load latest risk assessment
    try:
        risk_df = pd.read_csv('../../data/processed/risk_assessment.csv')
        alerts = risk_df[risk_df['AnomalyScore'] >= threshold]
        
        return jsonify({
            'organization_id': org_id,
            'alert_count': len(alerts),
            'alerts': alerts[['EmployeeID', 'Date', 'AnomalyScore', 'RiskLevel']].to_dict('records')
        })
    except:
        return jsonify({'error': 'No risk assessment data available'}), 404

@app.route('/employee_profile', methods=['GET'])
def employee_profile():
    """Get detailed profile for specific employee"""
    employee_id = request.args.get('employee_id')
    
    if not employee_id:
        return jsonify({'error': 'employee_id required'}), 400
    
    try:
        risk_df = pd.read_csv('../../data/processed/risk_assessment.csv')
        employee_data = risk_df[risk_df['EmployeeID'] == employee_id]
        
        if len(employee_data) == 0:
            return jsonify({'error': 'Employee not found'}), 404
        
        return jsonify({
            'employee_id': employee_id,
            'records': len(employee_data),
            'avg_risk_score': float(employee_data['AnomalyScore'].mean()),
            'max_risk_score': float(employee_data['AnomalyScore'].max()),
            'risk_distribution': employee_data['RiskLevel'].value_counts().to_dict(),
            'timeline': employee_data[['Date', 'AnomalyScore', 'RiskLevel']].to_dict('records')
        })
    except:
        return jsonify({'error': 'Data not available'}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)
