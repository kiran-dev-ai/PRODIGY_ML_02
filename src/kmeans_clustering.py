import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

class CustomerSegmentation:
    def __init__(self):
        self.models = {}
        self.best_k = {}
        self.silhouette_scores = {}
        
    def find_optimal_clusters(self, X, feature_type, max_k=10):
        wcss = []
        silhouette_scores = []
        k_range = range(2, max_k + 1)
        for k in k_range:
            kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
            kmeans.fit(X)
            wcss.append(kmeans.inertia_)
            silhouette_scores.append(silhouette_score(X, kmeans.labels_))
        optimal_k = k_range[np.argmax(silhouette_scores)]
        return optimal_k, wcss, silhouette_scores
    
    def perform_clustering(self, X, feature_type, n_clusters=None):
        if n_clusters is None:
            n_clusters, _, _ = self.find_optimal_clusters(X, feature_type)
        kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
        labels = kmeans.fit_predict(X)
        self.models[feature_type] = kmeans
        self.best_k[feature_type] = n_clusters
        return labels, kmeans
    
    def get_cluster_characteristics(self, original_data, labels, feature_names):
        df = original_data.copy()
        df['Cluster'] = labels
        cluster_summary = df.groupby('Cluster').agg({
            feature_names[0]: ['mean', 'std'],
            feature_names[1]: ['mean', 'std'],
            'CustomerID': 'count'
        }).round(2)
        return df
