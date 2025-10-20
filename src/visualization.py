import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import plotly.express as px

class Visualization:
    def __init__(self):
        plt.style.use('seaborn-v0_8')
        self.color_palette = sns.color_palette("husl", 10)
    
    def plot_clusters_2d(self, X, labels, centroids, feature_names, feature_type):
        plt.figure(figsize=(12, 8))
        scatter = plt.scatter(X[:, 0], X[:, 1], c=labels, cmap='viridis', alpha=0.7, s=50)
        plt.scatter(centroids[:, 0], centroids[:, 1], marker='*', s=300, c='red')
        plt.xlabel(feature_names[0])
        plt.ylabel(feature_names[1])
        plt.title(f'Customer Segments - {feature_type}')
        plt.colorbar(scatter, label='Cluster')
        plt.show()
    
    def plot_cluster_distribution(self, clustered_data, feature_type):
        plt.figure(figsize=(10, 6))
        cluster_counts = clustered_data['Cluster'].value_counts().sort_index()
        plt.bar(cluster_counts.index, cluster_counts.values, color=self.color_palette[:len(cluster_counts)])
        plt.xlabel('Cluster')
        plt.ylabel('Number of Customers')
        plt.title(f'Customer Distribution - {feature_type}')
        plt.show()
