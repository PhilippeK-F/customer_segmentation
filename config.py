# config.py
import os

# --- Paramètres Généraux ---
DATA_PATH = os.path.join("data", "raw", "OnlineRetail.csv") # Chemin du dataset
RANDOM_STATE = 42

# --- Mapping des Colonnes (À adapter selon le client) ---
# Clés : Noms standardisés attendus par le code
# Valeurs : Noms des colonnes dans le fichier CSV du client
COLUMN_MAPPING = {
    "invoice": "InvoiceNo",       # Identifiant unique de la transaction
    "date": "InvoiceDate",        # Date de la transaction
    "price": "UnitPrice",         # Prix unitaire
    "quantity": "Quantity",       # Quantité achetée
    "customer_id": "CustomerID",  # Identifiant client (peut être nul pour certains datasets)
    "description": "Description"  # Description du produit
}

# --- Paramètres de Prétraitement ---
# Seuils pour le nettoyage (ex: retirer les retours de marchandises)
REMOVE_NEGATIVE_QUANTITY = True
REMOVE_CANCELLED_INVOICES = True # Si le dataset contient des codes d'annulation (ex: 'C')

# --- Paramètres de Clustering ---
N_CLUSTERS_KMEANS = 5
DBSCAN_EPS = 0.5
DBSCAN_MIN_SAMPLES = 5
PCA_COMPONENTS = 3 # Pour visualisation 3D

# --- Paramètres Streamlit ---
THEME = "light"