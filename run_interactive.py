#!/usr/bin/env python3
"""
Interactive Customer Segmentation Runner
Simple launcher for VS Code with user prompts
"""

import os
import sys
from src.data_preprocessing import DataPreprocessor
from src.kmeans_clustering import CustomerSegmentation
from src.visualization import Visualization

def print_banner():
    """Print welcome banner"""
    print("=" * 60)
    print("CUSTOMER SEGMENTATION ANALYSIS")
    print("=" * 60)
    print("This tool analyzes mall customers and groups them into segments")
    print("based on their income and spending patterns.")
    print("=" * 60)

def get_user_choice():
    """Get user's choice for analysis type"""
    print("\nChoose Analysis Type:")
    print("1. Quick Analysis (5 clusters)")
    print("2. Custom Clusters (you choose number)")
    print("3. Optimal Clusters (auto-detect best number)")
    print("4. Exit")
    
    while True:
        try:
            choice = input("\nEnter your choice (1-4): ").strip()
            if choice in ['1', '2', '3', '4']:
                return choice
            else:
                print("Please enter 1, 2, 3, or 4")
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            sys.exit(0)

def get_cluster_number():
    """Get number of clusters from user"""
    while True:
        try:
            num = int(input("Enter number of clusters (2-10): "))
            if 2 <= num <= 10:
                return num
            else:
                print("Please enter a number between 2 and 10")
        except ValueError:
            print("Please enter a valid number")
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            sys.exit(0)

def run_analysis(n_clusters=None):
    """Run the customer segmentation analysis"""
    print(f"\nStarting analysis...")
    
    # Check if data file exists
    data_path = "data/Mall_Customers.csv"
    if not os.path.exists(data_path):
        print(f"Error: Data file not found at {data_path}")
        return False
    
    try:
        # Initialize components
        preprocessor = DataPreprocessor(data_path)
        segmentation = CustomerSegmentation()
        visualizer = Visualization()
        
        # Load and explore data
        print("Loading customer data...")
        data = preprocessor.load_data()
        print(f"Loaded {len(data)} customers")
        
        print("Exploring data...")
        preprocessor.explore_data()
        
        # Preprocess data
        print("Preprocessing data...")
        processed_data = preprocessor.preprocess_data()
        
        # Perform clustering
        print("Performing customer segmentation...")
        X_basic = processed_data['basic']
        basic_feature_names = processed_data['feature_names']['basic']
        
        if n_clusters is None:
            # Auto-detect optimal clusters
            optimal_k, _, _ = segmentation.find_optimal_clusters(X_basic, 'basic')
            print(f"Optimal number of clusters detected: {optimal_k}")
            labels_basic, kmeans_basic = segmentation.perform_clustering(X_basic, 'basic', n_clusters=optimal_k)
        else:
            labels_basic, kmeans_basic = segmentation.perform_clustering(X_basic, 'basic', n_clusters=n_clusters)
        
        # Get cluster characteristics
        clustered_data_basic = segmentation.get_cluster_characteristics(
            processed_data['original_data'], labels_basic, basic_feature_names
        )
        
        # Show results
        print("\nCLUSTERING RESULTS:")
        print("-" * 40)
        cluster_counts = clustered_data_basic['Cluster'].value_counts().sort_index()
        for cluster_id, count in cluster_counts.items():
            print(f"Cluster {cluster_id}: {count} customers")
        
        # Show cluster characteristics
        print("\nCLUSTER CHARACTERISTICS:")
        print("-" * 40)
        cluster_summary = clustered_data_basic.groupby('Cluster').agg({
            'Annual Income (k$)': ['mean', 'std'],
            'Spending Score (1-100)': ['mean', 'std']
        }).round(2)
        print(cluster_summary)
        
        # Generate visualizations
        print("\nGenerating visualizations...")
        visualizer.plot_clusters_2d(X_basic, labels_basic, kmeans_basic.cluster_centers_, basic_feature_names, 'basic')
        visualizer.plot_cluster_distribution(clustered_data_basic, 'basic')
        
        print("\nAnalysis completed successfully!")
        return True
        
    except Exception as e:
        print(f"Error during analysis: {str(e)}")
        return False

def main():
    """Main function"""
    print_banner()
    
    while True:
        choice = get_user_choice()
        
        if choice == '1':
            print("\nRunning Quick Analysis with 5 clusters...")
            success = run_analysis(n_clusters=5)
            
        elif choice == '2':
            n_clusters = get_cluster_number()
            print(f"\nRunning Custom Analysis with {n_clusters} clusters...")
            success = run_analysis(n_clusters=n_clusters)
            
        elif choice == '3':
            print("\nRunning Optimal Cluster Analysis...")
            success = run_analysis(n_clusters=None)
            
        elif choice == '4':
            print("\nThank you for using Customer Segmentation Analysis!")
            break
        
        if choice in ['1', '2', '3']:
            if success:
                print("\nAnalysis completed! Check the generated plots.")
            else:
                print("\nAnalysis failed. Please check the error messages above.")
            
            # Ask if user wants to run another analysis
            try:
                another = input("\nWould you like to run another analysis? (y/n): ").strip().lower()
                if another not in ['y', 'yes']:
                    print("\nThank you for using Customer Segmentation Analysis!")
                    break
            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break

if __name__ == "__main__":
    main()
