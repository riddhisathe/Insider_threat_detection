import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
import joblib

class IsolationForestDetector:
    """Unsupervised anomaly detection using Isolation Forest"""
    
    def __init__(self, contamination=0.02):
        self.model = IsolationForest(
            contamination=contamination,
            random_state=42,
            n_estimators=100
        )
        self.scaler = StandardScaler()
        self.feature_names = None
    
    def train(self, X, feature_names=None):
        """Train the Isolation Forest model"""
        self.feature_names = feature_names
        X_scaled = self.scaler.fit_transform(X)
        self.model.fit(X_scaled)
        return self
    
    def predict(self, X):
        """Predict anomalies (-1 = anomaly, 1 = normal)"""
        X_scaled = self.scaler.transform(X)
        predictions = self.model.predict(X_scaled)
        scores = self.model.score_samples(X_scaled)
        return predictions, scores
    
    def get_anomaly_scores(self, X):
        """Get normalized anomaly scores (0-1, higher = more anomalous)"""
        X_scaled = self.scaler.transform(X)
        scores = self.model.score_samples(X_scaled)
        # Normalize to 0-1 range
        normalized = (scores - scores.min()) / (scores.max() - scores.min())
        return 1 - normalized  # Invert so higher = more anomalous
    
    def save(self, path):
        """Save model to disk"""
        joblib.dump({'model': self.model, 'scaler': self.scaler, 'features': self.feature_names}, path)
    
    def load(self, path):
        """Load model from disk"""
        data = joblib.load(path)
        self.model = data['model']
        self.scaler = data['scaler']
        self.feature_names = data['features']
        return self
