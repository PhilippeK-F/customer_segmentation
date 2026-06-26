import pandas as pd
import config

def load_data(path: str = None) -> pd.DataFrame:
    """Charge le dataset depuis le chemin configuré."""
    if path is None:
        path = config.DATA_PATH
    
    # Gestion des encodages fréquents sur Kaggle
    try:
        df = pd.read_csv(path)
    except UnicodeDecodeError:
        df = pd.read_csv(path, encoding='latin1')
    
    # Renommage standardisé
    df = df.rename(columns=config.COLUMN_MAPPING)
    return df

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Nettoyage basique : retours, valeurs nulles, annulations."""
    # Suppression des lignes sans ID client si critique pour le clustering
    df = df.dropna(subset=[config.COLUMN_MAPPING['customer_id']])
    
    if config.REMOVE_NEGATIVE_QUANTITY:
        df = df[df[config.COLUMN_MAPPING['quantity']] > 0]
        
    if config.REMOVE_CANCELLED_INVOICES:
        # Exemple pour OnlineRetail : les factures annulées commencent par 'C'
        invoice_col = config.COLUMN_MAPPING['invoice']
        df = df[~df[invoice_col].astype(str).str.startswith('C')]
        
    return df