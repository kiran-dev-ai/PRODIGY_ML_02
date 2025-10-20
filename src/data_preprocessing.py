import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler

class DataPreprocessor:
    def __init__(self, data_path):
        self.data_path = data_path
        self.data = None
        self.scaler = StandardScaler()
        
    def load_data(self):
        try:
            self.data = pd.read_csv(self.data_path)
            return self.data
        except FileNotFoundError:
            print(f"File not found at {self.data_path}")
            return None
    
    def explore_data(self):
        if self.data is None:
            print("Load data first")
            return
        print(self.data.head())
        print(self.data.info())
        print(self.data.describe())
        print(self.data.isnull().sum())
    
    def preprocess_data(self):
        if self.data is None:
            print("Load data first")
            return None
        df = self.data.dropna()
        clustering_features = ['Annual Income (k$)', 'Spending Score (1-100)']
        comprehensive_features = ['Age', 'Annual Income (k$)', 'Spending Score (1-100)']
        X_basic = df[clustering_features].values
        X_comprehensive = df[comprehensive_features].values
        X_basic_scaled = self.scaler.fit_transform(X_basic)
        X_comprehensive_scaled = self.scaler.fit_transform(X_comprehensive)
        return {'basic': X_basic_scaled, 'comprehensive': X_comprehensive_scaled, 
                'feature_names': {'basic': clustering_features, 'comprehensive': comprehensive_features},
                'original_data': df}
