import pandas as pd
import numpy as np

def generate_profiles(df_original: pd.DataFrame, labels: np.ndarray, customer_col: str):
    """Fusionne les labels avec les données originales et calcule les moyennes par cluster."""
    df_profile = df_original.copy()
    df_profile['Cluster'] = labels
    
    # Calcul des moyennes pour les colonnes numériques clés
    numeric_cols = ['Recency', 'Frequency', 'Monetary']
    
    # Vérifier quelles colonnes existent
    existing_cols = [c for c in numeric_cols if c in df_profile.columns]
    
    if not existing_cols:
        return df_profile.groupby('Cluster').mean(numeric_only=True)
        
    profiles = df_profile.groupby('Cluster')[existing_cols].mean()
    
    # Ajout du nombre de clients par cluster
    profiles['Count'] = df_profile.groupby('Cluster').size()
    
    return profiles