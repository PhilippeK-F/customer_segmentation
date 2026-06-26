import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
import config

def create_rfm_features(df: pd.DataFrame) -> pd.DataFrame:
    """Calcule les métriques RFM par client."""
    date_col = config.COLUMN_MAPPING['date']
    customer_col = config.COLUMN_MAPPING['customer_id']
    price_col = config.COLUMN_MAPPING['price']
    qty_col = config.COLUMN_MAPPING['quantity']
    
    # Conversion date
    df[date_col] = pd.to_datetime(df[date_col])
    
    # Calcul du montant total par ligne
    df['TotalAmount'] = df[price_col] * df[qty_col]
    
    # Date de référence (max + 1 jour)
    snapshot_date = df[date_col].max() + pd.Timedelta(days=1)
    
    # Agrégation par client
    rfm = df.groupby(customer_col).agg({
        date_col: lambda x: (snapshot_date - x.max()).days, # Récence
        'InvoiceNo': 'count',                               # Fréquence
        'TotalAmount': 'sum'                                # Montant
    }).reset_index()
    
    rfm.columns = [customer_col, 'Recency', 'Frequency', 'Monetary']
    
    # Log transform pour réduire l'impact des outliers (souvent nécessaire en retail)
    rfm['Log_Frequency'] = np.log1p(rfm['Frequency'])
    rfm['Log_Monetary'] = np.log1p(rfm['Monetary'])
    
    return rfm

def scale_features(df: pd.DataFrame, features: list) -> tuple:
    """Standardise les features pour le clustering."""
    scaler = StandardScaler()
    scaled_data = scaler.fit_transform(df[features])
    return scaled_data, scaler