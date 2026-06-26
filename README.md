## Customer Segmentation Project
Une pipeline complète de segmentation client (RFM + Clustering) conçue pour être agnostique au dataset. Ce projet transforme des données transactionnelles brutes en insights actionnables via une architecture modulaire, industrialisable et facilement adaptable à n'importe quel client retail.

## Logique Métier : La Méthode RFM
Le projet ne se contente pas d'appliquer des algorithmes ; il structure l'analyse autour de la méthode RFM, standard du marketing relationnel :

Récence (Recency) : Depuis combien de jours le client n'a-t-il pas acheté ? (Plus c'est bas, mieux c'est).
Fréquence (Frequency) : Combien de fois le client a-t-il acheté ? (Indicateur de fidélité).
Montant (Monetary) : Quel est le chiffre d'affaires total généré ? (Indicateur de valeur).
Objectif : Transformer des milliers de lignes de transactions en 3 indicateurs clés par client, puis utiliser le Machine Learning non-supervisé pour regrouper automatiquement les clients aux comportements similaires.

## Architecture Technique
Le projet suit un flux de données linéaire en 4 étapes, assurant maintenabilité et évolutivité :

## 1. Configuration (config.py)
Le cerveau du système. Centralise les paramètres et le mapping des colonnes.

Rôle : Mapper les noms de colonnes spécifiques d'un client (ex: InvoiceNo) vers un standard interne (invoice).
Avantage : Adaptation à un nouveau dataset en modifiant un seul fichier, sans toucher à la logique métier.

## 2. Extraction & Transformation (src/pipelines/)
L'usine de traitement de la donnée.

extract.py : Chargement et nettoyage (suppression des retours, annulations, valeurs nulles).
transform.py :
Calcul des scores RFM.
Log-Transform : Réduction de l'impact des outliers (clients "géants") via log1p.
Standardisation : Scaling des données (Moyenne=0, Écart-type=1) indispensable pour KMeans.

## 3. Machine Learning (src/ml/)
Le moteur d'analyse.

clustering.py : Implémentation de KMeans (défaut), DBSCAN (détection d'outliers) et CAH (Hiérarchique). Inclut la réduction de dimensionnalité via PCA pour la visualisation.
profiling.py : Génération automatique des statistiques moyennes par cluster pour qualifier les segments (ex: "VIP", "Dormants", "Nouveaux").

## 4. Visualisation Interactive (src/visualization/)
Interface utilisateur finale développée avec Streamlit et Plotly.

Visualisation des clusters en 2D et 3D (projection PCA).
Tableaux de bord dynamiques avec heatmaps pour l'analyse des profils.
Interactivité complète (zoom, survol, filtres).

## 5 Guide d'Adaptation (Client Réel)
L'architecture est conçue pour minimiser les changements de code. Pour adapter ce projet à un nouveau client, suivez ces 3 étapes :

## -- Étape 1 : Préparer le Dataset
Placez votre fichier CSV dans le dossier data/raw/. (Si votre fichier est un Excel, convertissez-le en CSV ou adaptez la fonction load_data).

## -- Étape 2 : Configurer le Mapping
Ouvrez config.py et modifiez le dictionnaire COLUMN_MAPPING pour qu'il corresponde aux en-têtes de votre fichier CSV :

python
Copier
COLUMN_MAPPING = {
    "invoice": "NomColonneFacture_Dans_Votre_CSV",
    "date": "NomColonneDate",
    "price": "NomColonnePrixUnitaire",
    "quantity": "NomColonneQuantité",
    "customer_id": "NomColonneID_Client",
    "description": "NomColonneDescription"
}

## -- Étape 3 : Lancer
C'est tout ! Le reste de la pipeline s'adapte automatiquement.

## 6 Installation & Utilisation
Prérequis
Python 3.9+
Docker (optionnel, pour la conteneurisation)

## -- 1. Installation Locale
Créer et activer l'environnement virtuel
python3 -m venv venv
source venv/bin/activate  # Sur Windows : venv\Scripts\activate

# Installer les dépendances
pip install -r requirements.txt

## -- 2. Lancement du Dashboard
Assurez-vous d'avoir placé un fichier de données (ex: OnlineRetail.csv) dans data/raw/.

bash
Copier
streamlit run src/visualization/dashboard.py
L'application s'ouvrira automatiquement dans votre navigateur à l'adresse http://localhost:8501.

## -- 3. Utilisation avec Docker
Pour une mise en production isolée et reproductible :

# Construire l'image
docker build -t customer-segmentation .

# Lancer le conteneur
docker run --rm -p 8501:8501 customer-segmentation
📂 Structure du Projet
plain text
Copier
customer_segmentation/
├── config.py                 # Configuration unique (mapping, paramètres)
├── requirements.txt          # Dépendances Python
├── Dockerfile                # Configuration Docker
├── README.md                 # Ce fichier
├── data/
│   └── raw/                  # Dataset brut (à ajouter)
├── src/
│   ├── pipelines/
│   │   ├── extract.py        # Chargement et nettoyage
│   │   └── transform.py      # Feature engineering (RFM, Scaling)
│   ├── ml/
│   │   ├── clustering.py     # Algorithmes (KMeans, PCA, DBSCAN)
│   │   └── profiling.py      # Analyse statistique par cluster
│   └── visualization/
│       └── dashboard.py      # Application Streamlit
└── tests/                    # Tests unitaires (optionnel)

## 7 Stack Technique
Domaine	Technologies
Langage	Python 3.9+
Data & ML	Pandas, NumPy, Scikit-Learn, Scipy
Visualisation	Streamlit, Plotly
DevOps	Docker

## 8 Licence & Données
Dataset de démo : Online Retail (UCI Machine Learning Repository).

## Auteur :
Philippe Kirstetter-Fender, Data engineer en recherche d'opportunités professionnelles en France ou à l'étranger.



