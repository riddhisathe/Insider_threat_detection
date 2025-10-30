import pandas as pd
import numpy as np
from datetime import datetime, timedelta

class BehavioralFeatureExtractor:
    """Transform raw security logs into behavioral features per employee"""
    
    def __init__(self):
        self.feature_columns = []
    
    def extract_features(self, df):
        """Main feature extraction pipeline"""
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        df = df.sort_values('timestamp').reset_index(drop=True)
        
        # Group by employee and extract daily behavioral patterns
        features = []
        for employee_ip in df['employee_ip'].unique():
            emp_df = df[df['employee_ip'] == employee_ip]
            
            # Extract features per day
            for date in emp_df['timestamp'].dt.date.unique():
                day_df = emp_df[emp_df['timestamp'].dt.date == date]
                features.append(self._extract_daily_features(employee_ip, date, day_df))
        
        result_df = pd.DataFrame(features)
        # Only numeric columns for ML
        self.feature_columns = [c for c in result_df.columns 
                               if c not in ['EmployeeID', 'Date', 'Department', 'LoginTime', 'LogoutTime', 'AccessLevel', 'DeviceType']]
        return result_df
    
    def _extract_daily_features(self, employee_ip, date, day_df):
        """Extract behavioral features for a single employee-day"""
        
        # Login/Logout patterns
        login_events = day_df[day_df['event_type'].str.contains('login', case=False, na=False)]
        first_login = login_events['timestamp'].min() if len(login_events) > 0 else pd.NaT
        last_logout = day_df[day_df['event_type'] == 'logout']['timestamp'].max()
        
        # File access patterns
        file_events = day_df[day_df['event_type'].str.contains('file', case=False, na=False)]
        sensitive_files = day_df[day_df['file_path'].str.contains('sensitive|confidential|secret', case=False, na=False)]
        
        # Network activity
        network_events = day_df[day_df['event_type'].isin(['network_conn', 'upload', 'download'])]
        
        # USB activity
        usb_events = day_df[day_df['event_type'].str.contains('usb', case=False, na=False)]
        
        # Failed attempts
        failed_logins = day_df[(day_df['event_type'] == 'login_failed') | 
                               (day_df['outcome'].isin(['wrong_password', 'account_locked']))]
        
        # Off-hours activity (before 8 AM or after 6 PM)
        off_hours = day_df[(day_df['timestamp'].dt.hour < 8) | (day_df['timestamp'].dt.hour >= 18)]
        
        return {
            'EmployeeID': employee_ip,
            'Date': date,
            'Department': 'IT',  # Default, can be enriched
            'LoginTime': first_login.strftime('%H:%M:%S') if pd.notna(first_login) else 'N/A',
            'LogoutTime': last_logout.strftime('%H:%M:%S') if pd.notna(last_logout) else 'N/A',
            'AccessedFiles': len(file_events),
            'FileAccessFrequency': len(file_events) / max(len(day_df), 1),
            'AccessLevel': 'standard',  # Can be enriched from privilege_escalation events
            'NetworkActivityVolume': network_events['bytes_transferred'].sum(),
            'USBUsageCount': len(usb_events),
            'FailedLoginAttempts': len(failed_logins),
            'DeviceType': 'workstation',
            'RemoteAccess': int(any(day_df['dest_ip'].notna())),
            'EmailActivityCount': len(day_df[day_df['event_type'].str.contains('email', case=False, na=False)]),
            'DataTransferSize': day_df['bytes_transferred'].sum(),
            'TimeOnSensitiveFiles': len(sensitive_files),
            'OffHoursActivity': len(off_hours),
            'PrivilegeEscalations': len(day_df[day_df['event_type'] == 'privilege_escalation']),
            'ConfigChanges': len(day_df[day_df['event_type'] == 'config_change']),
            'TotalEvents': len(day_df),
            'UniqueProcesses': day_df['process_name'].nunique(),
            'ForeignIPConnections': day_df['dest_ip'].nunique() if day_df['dest_ip'].notna().any() else 0
        }

if __name__ == "__main__":
    extractor = BehavioralFeatureExtractor()
    df = pd.read_csv('../../data/raw/insider_threat_dataset.csv')
    features_df = extractor.extract_features(df)
    features_df.to_csv('../../data/processed/behavioral_features.csv', index=False)
    print(f"✅ Extracted {len(features_df)} behavioral feature records")
    print(f"✅ Features: {extractor.feature_columns}")
