import shap
import numpy as np
import pandas as pd

class ThreatExplainer:
    """Generate explanations for threat predictions using SHAP"""
    
    def __init__(self, model, feature_names):
        self.model = model
        self.feature_names = feature_names
        self.explainer = None
    
    def initialize_explainer(self, X_background):
        """Initialize SHAP explainer with background data"""
        self.explainer = shap.TreeExplainer(self.model, X_background)
        return self
    
    def explain_prediction(self, X_instance):
        """Generate SHAP explanation for a single prediction"""
        if self.explainer is None:
            raise ValueError("Explainer not initialized. Call initialize_explainer first.")
        
        shap_values = self.explainer.shap_values(X_instance)
        
        # Get top contributing features
        if isinstance(shap_values, list):
            shap_values = shap_values[1]  # For binary classification
        
        feature_contributions = list(zip(self.feature_names, shap_values[0]))
        feature_contributions.sort(key=lambda x: abs(x[1]), reverse=True)
        
        return feature_contributions[:5]  # Top 5 features
    
    def generate_explanation_text(self, feature_contributions, X_instance):
        """Generate human-readable explanation"""
        explanations = []
        for feature, contribution in feature_contributions:
            idx = self.feature_names.index(feature)
            value = X_instance[0][idx]
            
            if contribution > 0:
                explanations.append(f"• {feature} = {value:.2f} (increases risk by {abs(contribution):.3f})")
            else:
                explanations.append(f"• {feature} = {value:.2f} (decreases risk by {abs(contribution):.3f})")
        
        return "\n".join(explanations)
    
    def batch_explain(self, X):
        """Generate explanations for multiple instances"""
        shap_values = self.explainer.shap_values(X)
        if isinstance(shap_values, list):
            shap_values = shap_values[1]
        
        return pd.DataFrame(shap_values, columns=self.feature_names)
