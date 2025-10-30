import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.feature_extraction.text import TfidfVectorizer
import mysql.connector
from datetime import datetime
import json

class DataPreprocessor:
    def __init__(self, db_config):
        self.db_config = db_config
        self.event_encoder = LabelEncoder()
        self.process_encoder = LabelEncoder()
        self.scaler = StandardScaler()
        self.tfidf_vectorizer = TfidfVectorizer(max_features=50, stop_words='english')
        
    def load_and_preprocess_data(self, csv_path):
        """Load CSV data and preprocess for ML pipeline"""
        df = pd.read_csv(csv_path)
        
        # Parse timestamp features
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        df['hour_of_day'] = df['timestamp'].dt.hour
        df['day_of_week'] = df['timestamp'].dt.dayofweek
        df['is_work_hours'] = ((df['hour_of_day'] >= 8) & (df['hour_of_day'] <= 18)).astype(int)
        
        # Handle missing values
        df['process_name'] = df['process_name'].fillna('unknown')
        df['filename'] = df['filename'].fillna('')
        df['file_path'] = df['file_path'].fillna('')
        df['dest_ip'] = df['dest_ip'].fillna('')
        df['url'] = df['url'].fillna('')
        
        # Create sequence groups by IP and time windows (30-minute windows)
        df['time_window'] = df['timestamp'].dt.floor('30min')
        df['sequence_id'] = df['employee_ip'] + '_' + df['time_window'].astype(str)
        
        # Save cleaned dataset
        df.to_csv('cleaned_insider_threat_dataset.csv', index=False)
        
        return df
    
    def create_feature_vectors(self, df, sequence_length=10):
        """Convert log sequences to fixed-size feature vectors"""
        feature_vectors = []
        
        # Encode categorical features
        df['event_type_encoded'] = self.event_encoder.fit_transform(df['event_type'])
        df['process_encoded'] = self.process_encoder.fit_transform(df['process_name'])
        
        # Group by sequence_id and create sequences
        for seq_id, group in df.groupby('sequence_id'):
            if len(group) < 2:  # Skip single-event sequences
                continue
                
            group = group.sort_values('timestamp').reset_index(drop=True)
            
            # Create sliding windows of sequence_length
            for i in range(len(group) - sequence_length + 1):
                window = group.iloc[i:i+sequence_length]
                
                # Extract features for each event in sequence
                sequence_features = []
                for _, event in window.iterrows():
                    event_features = [
                        event['event_type_encoded'],
                        event['process_encoded'],
                        event['hour_of_day'],
                        event['day_of_week'],
                        event['is_work_hours'],
                        np.log1p(event['bytes_transferred']),  # Log transform
                        len(event['filename']),
                        len(event['file_path']),
                        1 if event['dest_ip'] else 0,  # Has external connection
                        1 if 'fail' in event['outcome'].lower() else 0  # Failed operation
                    ]
                    sequence_features.extend(event_features)
                
                # Pad or truncate to fixed size
                target_size = sequence_length * 10  # 10 features per event
                if len(sequence_features) < target_size:
                    sequence_features.extend([0] * (target_size - len(sequence_features)))
                else:
                    sequence_features = sequence_features[:target_size]
                
                feature_vectors.append({
                    'ip_address': window.iloc[0]['employee_ip'],
                    'sequence_id': f"{seq_id}_{i}",
                    'features': sequence_features,
                    'sequence_length': len(window),
                    'timestamp': window.iloc[-1]['timestamp']
                })
        
        return feature_vectors
    
    def store_processed_data(self, df, feature_vectors):
        """Store processed data in database"""
        conn = mysql.connector.connect(**self.db_config)
        cursor = conn.cursor()
        
        # Insert employee routines
        unique_ips = df['employee_ip'].unique()
        for ip in unique_ips:
            cursor.execute("""
                INSERT IGNORE INTO EmployeeRoutine (IP_Address, Username, Role, Department)
                VALUES (%s, %s, %s, %s)
            """, (ip, f"user_{ip.split('.')[-1]}", "analyst", "IT"))
        
        # Insert activity logs
        for _, row in df.iterrows():
            cursor.execute("""
                INSERT INTO EmployeeActivity 
                (IP_Address, Timestamp, Event_Type, Process_Name, Process_Hash, 
                 Filename, File_Path, Bytes_Transferred, Dest_IP, Dest_Port, 
                 URL, Protocol, Outcome, Event_ID, Hour_Of_Day, Day_Of_Week, Is_Work_Hours)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                row['employee_ip'], row['timestamp'], row['event_type'],
                row['process_name'], row['process_hash'], row['filename'],
                row['file_path'], row['bytes_transferred'], row['dest_ip'],
                row['dest_port'], row['url'], row['protocol'], row['outcome'],
                row['event_id'], row['hour_of_day'], row['day_of_week'], row['is_work_hours']
            ))
        
        # Insert feature vectors
        for fv in feature_vectors:
            cursor.execute("""
                INSERT INTO FeatureVectors 
                (IP_Address, Sequence_ID, Feature_Vector, Sequence_Length)
                VALUES (%s, %s, %s, %s)
            """, (
                fv['ip_address'], fv['sequence_id'], 
                json.dumps(fv['features']), fv['sequence_length']
            ))
        
        conn.commit()
        cursor.close()
        conn.close()

# Usage
if __name__ == "__main__":
    # Get MySQL password from user
    import getpass
    mysql_password = getpass.getpass('Enter MySQL root password: ')
    
    db_config = {
        'host': 'localhost',
        'user': 'root',
        'password': mysql_password,
        'database': 'InsiderThreatDB'
    }
    
    preprocessor = DataPreprocessor(db_config)
    df = preprocessor.load_and_preprocess_data('insider_threat_dataset.csv')
    print(f"✅ Cleaned dataset saved: cleaned_insider_threat_dataset.csv")
    print(f"✅ Loaded {len(df)} events")
    
    feature_vectors = preprocessor.create_feature_vectors(df)
    print(f"✅ Created {len(feature_vectors)} feature vectors")
    
    # Only store to database if MySQL is configured
    try:
        preprocessor.store_processed_data(df, feature_vectors)
        print(f"✅ Data stored in database successfully")
    except Exception as e:
        print(f"⚠️ Database storage skipped: {e}")
        print("Cleaned dataset and feature vectors are saved locally.")