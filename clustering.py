from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.decomposition import PCA

def fit_kmeans_pca(block_data, indicator_columns, random_state=42, k_values=range(2, 7)):
    """Fit candidate K-means models and PCA. Input must be one row per block."""
    X = block_data[indicator_columns].astype(float)
    X_scaled = StandardScaler().fit_transform(X)
    scores = []
    models = {}
    for k in k_values:
        if k >= len(block_data):
            continue
        model = KMeans(n_clusters=k, random_state=random_state, n_init=20)
        labels = model.fit_predict(X_scaled)
        sil = silhouette_score(X_scaled, labels)
        scores.append({"k": k, "inertia": model.inertia_, "silhouette": sil})
        models[k] = (model, labels)
    pca = PCA(n_components=2, random_state=random_state)
    components = pca.fit_transform(X_scaled)
    return scores, models, pca, components
