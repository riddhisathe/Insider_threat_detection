import pandas as pd
import numpy as np
import sys
sys.path.append('src')

from preprocessing.feature_engineering import BehavioralFeatureExtractor
from models.isolation_forest_model import IsolationForestDetector
from models.lstm_autoencoder import LSTMAutoencoder
from models.ensemble_model import EnsembleRiskScorer

def main():
    print("=" * 60)
    print("INSIDER THREAT DETECTION - TRAINING PIPELINE")
    print("=" * 60)
    
    # Step 1: Feature Engineering
    print("\n[1/5] Extracting behavioral features from raw logs...")
    extractor = BehavioralFeatureExtractor()
    raw_df = pd.read_csv('data/raw/insider_threat_dataset.csv')
    features_df = extractor.extract_features(raw_df)
    features_df.to_csv('data/processed/behavioral_features.csv', index=False)
    print(f"[OK] Extracted {len(features_df)} behavioral records")
    print(f"[OK] Features: {len(extractor.feature_columns)} columns")
    
    # Prepare feature matrix
    X = features_df[extractor.feature_columns].fillna(0).values
    
    # Step 2: Train Isolation Forest
    print("\n[2/5] Training Isolation Forest (unsupervised)...")
    if_model = IsolationForestDetector(contamination=0.02)
    if_model.train(X, feature_names=extractor.feature_columns)
    if_scores = if_model.get_anomaly_scores(X)
    if_model.save('models/isolation_forest.pkl')
    print(f"[OK] Isolation Forest trained - Detected {(if_scores > 0.5).sum()} anomalies")
    
    # Step 3: Train LSTM Autoencoder
    print("\n[3/5] Training LSTM Autoencoder...")
    lstm_model = LSTMAutoencoder(sequence_length=min(10, len(X)//2), n_features=X.shape[1])
    lstm_model.build_model()
    history = lstm_model.train(X, epochs=30, batch_size=16)
    lstm_scores = lstm_model.get_anomaly_scores(X)
    lstm_model.save('models/lstm_autoencoder')
    print(f"[OK] LSTM Autoencoder trained - Final loss: {history.history['loss'][-1]:.4f}")
    
    # Step 4: Ensemble Model
    print("\n[4/5] Creating ensemble risk scores...")
    ensemble = EnsembleRiskScorer()
    
    # Pad LSTM scores to match length
    if len(lstm_scores) < len(if_scores):
        lstm_scores = np.pad(lstm_scores, (0, len(if_scores) - len(lstm_scores)), mode='edge')
    
    ensemble_scores = ensemble.compute_ensemble_score(if_scores, lstm_scores)
    risk_levels = ensemble.classify_risk(ensemble_scores)
    
    # Add results to dataframe
    features_df['AnomalyScore'] = ensemble_scores
    features_df['RiskLevel'] = risk_levels
    features_df.to_csv('data/processed/risk_assessment.csv', index=False)
    
    print(f"[OK] Ensemble scores computed")
    print(f"   - Critical: {risk_levels.count('Critical')}")
    print(f"   - High: {risk_levels.count('High')}")
    print(f"   - Medium: {risk_levels.count('Medium')}")
    print(f"   - Low: {risk_levels.count('Low')}")
    
    # Step 5: Summary
    print("\n[5/5] Training complete!")
    print("\n" + "=" * 60)
    print("SAVED ARTIFACTS:")
    print("=" * 60)
    print("[OK] models/isolation_forest.pkl")
    print("[OK] models/lstm_autoencoder_model.h5")
    print("[OK] data/processed/behavioral_features.csv")
    print("[OK] data/processed/risk_assessment.csv")
    print("\n[SUCCESS] System ready for deployment!")

if __name__ == "__main__":
    main()
