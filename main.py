from src.data_preprocessing import DataPreprocessor
from src.kmeans_clustering import CustomerSegmentation
from src.visualization import Visualization

def main():
    data_path = "data/Mall_Customers.csv"
    preprocessor = DataPreprocessor(data_path)
    segmentation = CustomerSegmentation()
    visualizer = Visualization()
    
    data = preprocessor.load_data()
    preprocessor.explore_data()
    processed_data = preprocessor.preprocess_data()
    
    X_basic = processed_data['basic']
    basic_feature_names = processed_data['feature_names']['basic']
    labels_basic, kmeans_basic = segmentation.perform_clustering(X_basic, 'basic', n_clusters=5)
    clustered_data_basic = segmentation.get_cluster_characteristics(processed_data['original_data'], labels_basic, basic_feature_names)
    
    visualizer.plot_clusters_2d(X_basic, labels_basic, kmeans_basic.cluster_centers_, basic_feature_names, 'basic')
    visualizer.plot_cluster_distribution(clustered_data_basic, 'basic')
    
if __name__ == "__main__":
    main()
