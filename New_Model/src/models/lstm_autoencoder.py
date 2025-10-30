import numpy as np
import tensorflow as tf
from tensorflow import keras
from sklearn.preprocessing import StandardScaler

class LSTMAutoencoder:
    """LSTM Autoencoder for sequence-based anomaly detection"""
    
    def __init__(self, sequence_length=10, n_features=20):
        self.sequence_length = sequence_length
        self.n_features = n_features
        self.model = None
        self.scaler = StandardScaler()
        self.threshold = None
    
    def build_model(self):
        """Build LSTM Autoencoder architecture"""
        # Encoder
        inputs = keras.Input(shape=(self.sequence_length, self.n_features))
        encoded = keras.layers.LSTM(64, activation='relu', return_sequences=True)(inputs)
        encoded = keras.layers.LSTM(32, activation='relu', return_sequences=False)(encoded)
        
        # Decoder
        decoded = keras.layers.RepeatVector(self.sequence_length)(encoded)
        decoded = keras.layers.LSTM(32, activation='relu', return_sequences=True)(decoded)
        decoded = keras.layers.LSTM(64, activation='relu', return_sequences=True)(decoded)
        decoded = keras.layers.TimeDistributed(keras.layers.Dense(self.n_features))(decoded)
        
        self.model = keras.Model(inputs, decoded)
        self.model.compile(optimizer='adam', loss='mse')
        return self
    
    def prepare_sequences(self, X):
        """Convert data to sequences"""
        sequences = []
        for i in range(len(X) - self.sequence_length + 1):
            sequences.append(X[i:i+self.sequence_length])
        return np.array(sequences)
    
    def train(self, X, epochs=50, batch_size=32):
        """Train the autoencoder"""
        X_scaled = self.scaler.fit_transform(X)
        X_seq = self.prepare_sequences(X_scaled)
        
        if self.model is None:
            self.build_model()
        
        history = self.model.fit(
            X_seq, X_seq,
            epochs=epochs,
            batch_size=batch_size,
            validation_split=0.1,
            verbose=0
        )
        
        # Calculate reconstruction error threshold (95th percentile)
        reconstructions = self.model.predict(X_seq, verbose=0)
        mse = np.mean(np.power(X_seq - reconstructions, 2), axis=(1, 2))
        self.threshold = np.percentile(mse, 95)
        
        return history
    
    def get_anomaly_scores(self, X):
        """Get reconstruction error as anomaly score"""
        X_scaled = self.scaler.transform(X)
        X_seq = self.prepare_sequences(X_scaled)
        
        reconstructions = self.model.predict(X_seq, verbose=0)
        mse = np.mean(np.power(X_seq - reconstructions, 2), axis=(1, 2))
        
        # Normalize scores
        normalized = mse / (self.threshold + 1e-10)
        return np.clip(normalized, 0, 1)
    
    def save(self, path):
        """Save model"""
        self.model.save(f"{path}_model.h5")
        np.save(f"{path}_threshold.npy", self.threshold)
        np.save(f"{path}_scaler_mean.npy", self.scaler.mean_)
        np.save(f"{path}_scaler_scale.npy", self.scaler.scale_)
    
    def load(self, path):
        """Load model"""
        self.model = keras.models.load_model(f"{path}_model.h5")
        self.threshold = np.load(f"{path}_threshold.npy")
        self.scaler.mean_ = np.load(f"{path}_scaler_mean.npy")
        self.scaler.scale_ = np.load(f"{path}_scaler_scale.npy")
        return self
