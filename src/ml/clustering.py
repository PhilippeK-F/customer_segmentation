import numpy as np
from sklearn.cluster import KMeans, DBSCAN
from sklearn.decomposition import PCA
from scipy.cluster.hierarchy import linkage, fcluster
import config

def apply_kmeans(data: np.ndarray, n_clusters: int = None):
    if n_clusters is None:
        n_clusters = config.N_CLUSTERS_KMEANS
    kmeans = KMeans(n_clusters=n_clusters, random_state=config.RANDOM_STATE, n_init='auto')
    labels = kmeans.fit_predict(data)
    return labels, kmeans

def apply_dbscan(data: np.ndarray, eps: float = None, min_samples: int = None):
    if eps is None: eps = config.DBSCAN_EPS
    if min_samples is None: min_samples = config.DBSCAN_MIN_SAMPLES
    
    db = DBSCAN(eps=eps, min_samples=min_samples)
    labels = db.fit_predict(data)
    return labels, db

def apply_hierarchical(data: np.ndarray, n_clusters: int = None):
    if n_clusters is None:
        n_clusters = config.N_CLUSTERS_KMEANS
        
    # Méthode de liaison (ward, complete, average)
    Z = linkage(data, method='ward')
    labels = fcluster(Z, t=n_clusters, criterion='maxclust')
    return labels, Z

def reduce_dimensions(data: np.ndarray, n_components: int = None):
    if n_components is None:
        n_components = config.PCA_COMPONENTS
    pca = PCA(n_components=n_components, random_state=config.RANDOM_STATE)
    pca_data = pca.fit_transform(data)
    return pca_data, pca