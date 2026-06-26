import streamlit as st
import plotly.express as px
import pandas as pd
import sys
import os

# Ajout du chemin racine pour les imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import config
from src.pipelines.extract import load_data, clean_data
from src.pipelines.transform import create_rfm_features, scale_features
from src.ml.clustering import apply_kmeans, reduce_dimensions
from src.ml.profiling import generate_profiles

st.set_page_config(page_title="Segmentation Clients", layout="wide")

st.title("🎯 Segmentation Clients & Profiling")
st.markdown("Dashboard interactif pour l'analyse de clusters (KMeans + PCA).")

# --- Chargement des données ---
@st.cache_data
def get_processed_data():
    df_raw = load_data()
    df_clean = clean_data(df_raw)
    df_rfm = create_rfm_features(df_clean)
    
    features = ['Recency', 'Log_Frequency', 'Log_Monetary']
    X_scaled, scaler = scale_features(df_rfm, features)
    
    # Clustering
    labels, model = apply_kmeans(X_scaled)
    df_rfm['Cluster'] = labels
    
    # PCA pour viz
    pca_data, pca_model = reduce_dimensions(X_scaled, n_components=3)
    df_rfm['PCA_1'] = pca_data[:, 0]
    df_rfm['PCA_2'] = pca_data[:, 1]
    df_rfm['PCA_3'] = pca_data[:, 2]
    
    return df_rfm, df_clean

df_rfm, df_clean = get_processed_data()

# --- Sidebar ---
st.sidebar.header("Configuration")
view_mode = st.sidebar.selectbox("Vue", ["2D", "3D", "Profils Détaillés"])

# --- Affichage Principal ---
if view_mode in ["2D", "3D"]:
    st.subheader(f"Visualisation des Segments ({view_mode})")
    
    color_map = {0: 'blue', 1: 'green', 2: 'red', 3: 'purple', 4: 'orange'}
    
    if view_mode == "2D":
        fig = px.scatter(
            df_rfm, x='PCA_1', y='PCA_2', 
            color='Cluster', 
            title="Projection PCA 2D des Clients",
            color_discrete_map=color_map,
            hover_data=['Recency', 'Frequency', 'Monetary']
        )
    else:
        fig = px.scatter_3d(
            df_rfm, x='PCA_1', y='PCA_2', z='PCA_3',
            color='Cluster',
            title="Projection PCA 3D des Clients",
            color_discrete_map=color_map,
            opacity=0.7
        )
    
    st.plotly_chart(fig, use_container_width=True)

elif view_mode == "Profils Détaillés":
    st.subheader("Profils Moyens par Cluster")
    
    # Calcul des profils
    profiles = generate_profiles(df_rfm, df_rfm['Cluster'].values, config.COLUMN_MAPPING['customer_id'])
    
    # Affichage tableau
    st.dataframe(profiles.style.format("{:.2f}").background_gradient(cmap="viridis"))
    # Interprétation automatique simple
    st.info("""
    **Guide de lecture :**
    - **Récence faible** = Client récent (bon signe).
    - **Fréquence élevée** = Client fidèle.
    - **Monétaire élevé** = Gros spendeur.
    *Adaptez l'interprétation selon le contexte métier du client.*
    """)

# --- Footer ---
st.markdown("---")
st.caption(f"Projet réalisé avec Python, Scikit-Learn & Streamlit. Dataset: {config.DATA_PATH}")