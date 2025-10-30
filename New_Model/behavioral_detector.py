"""ML-based behavioral anomaly detection"""
import mysql.connector
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from sklearn.ensemble import IsolationForest
import pickle
import os
import time

class BehavioralDetector:
    def __init__(self, db_config, model_path='models/isolation_forest.pkl'):
        self.db_config = db_config
        self.model = None
        self.load_model(model_path)
        
    def load_model(self, path):
        if os.path.exists(path):
            try:
                with open(path, 'rb') as f:
                    self.model = pickle.load(f)
                print(f"[INFO] Model loaded from {path}")
            except Exception as e:
                print(f"[WARNING] Could not load model: {e}")
                print(f"[INFO] Creating new model")
                self.model = IsolationForest(contamination=0.02, random_state=42)
        else:
            print(f"[INFO] Model not found, creating new model")
            self.model = IsolationForest(contamination=0.02, random_state=42)
    
    def get_db(self):
        return mysql.connector.connect(**self.db_config)
    
    def extract_features(self, ip, date):
        """Extract behavioral features for a user on a specific date"""
        conn = self.get_db()
        cursor = conn.cursor(dictionary=True)
        
        # Get activities for the date
        cursor.execute("""
            SELECT * FROM user_activity 
            WHERE IPAddress=%s AND DATE(Timestamp)=%s
        """, (ip, date))
        activities = cursor.fetchall()
        cursor.close()
        conn.close()
        
        if not activities:
            return None
        
        # Extract features
        features = {
            'TotalEvents': len(activities),
            'FileAccessCount': sum(1 for a in activities if 'file' in a['EventType'].lower()),
            'NetworkActivityVolume': sum(a['BytesTransferred'] or 0 for a in activities),
            'USBUsageCount': sum(1 for a in activities if 'usb' in a['EventType'].lower()),
            'FailedLoginAttempts': sum(1 for a in activities if 'failed' in a['EventType'].lower()),
            'OffHoursActivity': sum(1 for a in activities if a['Timestamp'].hour < 8 or a['Timestamp'].hour > 18),
            'PrivilegeEscalations': sum(1 for a in activities if 'privilege' in a['EventType'].lower()),
            'DataTransferSize': sum(a['BytesTransferred'] or 0 for a in activities if a['DestIP']),
            'UniqueDestIPs': len(set(a['DestIP'] for a in activities if a['DestIP'])),
            'ProcessStartCount': sum(1 for a in activities if 'process_start' in a['EventType'].lower()),
        }
        
        return features
    
    def analyze_user_behavior(self, ip):
        """Analyze user behavior and detect anomalies"""
        today = datetime.now().date()
        features = self.extract_features(ip, today)
        
        if not features:
            return None
        
        # Convert to array
        feature_array = np.array([[
            features['TotalEvents'],
            features['FileAccessCount'],
            features['NetworkActivityVolume'],
            features['USBUsageCount'],
            features['FailedLoginAttempts'],
            features['OffHoursActivity'],
            features['PrivilegeEscalations'],
            features['DataTransferSize'],
            features['UniqueDestIPs'],
            features['ProcessStartCount']
        ]])
        
        # Predict anomaly
        if self.model:
            prediction = self.model.predict(feature_array)[0]
            score = self.model.score_samples(feature_array)[0]
            
            # Normalize score to 0-1
            anomaly_score = 1 / (1 + np.exp(score))
            
            # Determine risk level
            if anomaly_score > 0.8:
                risk_level = 'Critical'
            elif anomaly_score > 0.6:
                risk_level = 'High'
            elif anomaly_score > 0.4:
                risk_level = 'Medium'
            else:
                risk_level = 'Low'
            
            # Save to database
            self.save_task_insight(ip, today, features, anomaly_score, risk_level)
            
            # Create alert if anomalous
            if prediction == -1:
                self.create_behavioral_alert(ip, features, anomaly_score, risk_level)
            
            return {
                'anomaly_score': float(anomaly_score),
                'risk_level': risk_level,
                'is_anomaly': prediction == -1
            }
        
        return None
    
    def save_task_insight(self, ip, date, features, score, risk):
        """Save behavioral insights to database"""
        conn = self.get_db()
        cursor = conn.cursor()
        
        query = """INSERT INTO task_insights 
                   (IPAddress, Date, TotalEvents, FileAccessCount, NetworkActivityVolume,
                    USBUsageCount, FailedLoginAttempts, OffHoursActivity, PrivilegeEscalations,
                    DataTransferSize, AnomalyScore, RiskLevel)
                   VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                   ON DUPLICATE KEY UPDATE
                   TotalEvents=VALUES(TotalEvents), AnomalyScore=VALUES(AnomalyScore),
                   RiskLevel=VALUES(RiskLevel)"""
        
        values = (
            ip, date, features['TotalEvents'], features['FileAccessCount'],
            features['NetworkActivityVolume'], features['USBUsageCount'],
            features['FailedLoginAttempts'], features['OffHoursActivity'],
            features['PrivilegeEscalations'], features['DataTransferSize'],
            score, risk
        )
        
        cursor.execute(query, values)
        conn.commit()
        cursor.close()
        conn.close()
    
    def create_behavioral_alert(self, ip, features, score, risk):
        """Create alert for behavioral anomaly"""
        conn = self.get_db()
        cursor = conn.cursor()
        
        # Identify key anomalies
        anomalies = []
        if features['OffHoursActivity'] > 5:
            anomalies.append(f"{features['OffHoursActivity']} off-hours activities")
        if features['USBUsageCount'] > 3:
            anomalies.append(f"{features['USBUsageCount']} USB connections")
        if features['FailedLoginAttempts'] > 2:
            anomalies.append(f"{features['FailedLoginAttempts']} failed logins")
        if features['DataTransferSize'] > 100000000:
            anomalies.append(f"Large data transfer ({features['DataTransferSize']/1e6:.1f}MB)")
        
        description = f"Behavioral anomaly detected (Score: {score:.2f}). " + ", ".join(anomalies)
        
        query = """INSERT INTO alert_logs 
                   (IPAddress, Timestamp, EventType, Severity, Description)
                   VALUES (%s, %s, %s, %s, %s)"""
        
        cursor.execute(query, (ip, datetime.now(), 'behavioral_anomaly', risk, description))
        alert_id = cursor.lastrowid
        conn.commit()
        cursor.close()
        conn.close()
        
        # Trigger real-time alert
        try:
            import requests
            requests.post('http://localhost:5000/api/trigger_alert', 
                         json={'alert_id': alert_id}, timeout=1)
        except:
            pass
        
        print(f"[ALERT] Behavioral anomaly for {ip}: {description}")
    
    def monitor_all_users(self):
        """Monitor all active users"""
        conn = self.get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT DISTINCT IPAddress FROM organization WHERE IPAddress != 'ADMIN'")
        users = [row[0] for row in cursor.fetchall()]
        cursor.close()
        conn.close()
        
        for ip in users:
            result = self.analyze_user_behavior(ip)
            if result:
                print(f"[INFO] {ip}: Risk={result['risk_level']}, Score={result['anomaly_score']:.3f}")
    
    def run_continuous(self, interval=300):
        """Run continuous monitoring"""
        print("="*70)
        print("BEHAVIORAL ANOMALY DETECTOR")
        print("="*70)
        print(f"Monitoring interval: {interval} seconds")
        print("Press Ctrl+C to stop")
        print("="*70)
        
        while True:
            try:
                self.monitor_all_users()
                time.sleep(interval)
            except KeyboardInterrupt:
                print("\n[STOPPED] Detector stopped")
                break
            except Exception as e:
                print(f"[ERROR] {e}")
                time.sleep(interval)

if __name__ == "__main__":
    import sys
    import getpass
    
    if len(sys.argv) > 1:
        mysql_password = sys.argv[1]
    else:
        print("Enter MySQL credentials:")
        mysql_password = getpass.getpass('MySQL root password: ')
    
    db_config = {
        'host': 'localhost',
        'user': 'root',
        'password': mysql_password,
        'database': 'InsiderThreatDB'
    }
    
    detector = BehavioralDetector(db_config)
    detector.run_continuous(interval=300)  # Check every 5 minutes
