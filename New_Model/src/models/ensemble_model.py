import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import joblib

class EnsembleRiskScorer:
    """Ensemble model combining multiple detection methods"""
    
    def __init__(self, weights={'isolation_forest': 0.3, 'lstm': 0.4, 'random_forest': 0.3}):
        self.weights = weights
        self.rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.scaler = StandardScaler()
        self.trained = False
    
    def train_supervised(self, X, y):
        """Train Random Forest on labeled data"""
        X_scaled = self.scaler.fit_transform(X)
        self.rf_model.fit(X_scaled, y)
        self.trained = True
        return self
    
    def compute_ensemble_score(self, if_scores, lstm_scores, rf_probs=None):
        """Combine scores from multiple models"""
        ensemble_scores = (
            self.weights['isolation_forest'] * if_scores +
            self.weights['lstm'] * lstm_scores
        )
        
        if rf_probs is not None and self.trained:
            ensemble_scores += self.weights['random_forest'] * rf_probs
        
        return np.clip(ensemble_scores, 0, 1)
    
    def classify_risk(self, scores):
        """Classify risk levels based on scores"""
        risk_levels = []
        for score in scores:
            if score >= 0.7:
                risk_levels.append('Critical')
            elif score >= 0.5:
                risk_levels.append('High')
            elif score >= 0.3:
                risk_levels.append('Medium')
            else:
                risk_levels.append('Low')
        return risk_levels
    
    def get_feature_importance(self):
        """Get feature importance from Random Forest"""
        if not self.trained:
            return None
        return self.rf_model.feature_importances_
    
    def save(self, path):
        """Save ensemble model"""
        joblib.dump({
            'rf_model': self.rf_model,
            'scaler': self.scaler,
            'weights': self.weights,
            'trained': self.trained
        }, path)
    
    def load(self, path):
        """Load ensemble model"""
        data = joblib.load(path)
        self.rf_model = data['rf_model']
        self.scaler = data['scaler']
        self.weights = data['weights']
        self.trained = data['trained']
        return self
