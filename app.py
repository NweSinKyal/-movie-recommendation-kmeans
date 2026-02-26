import pandas as pd
import numpy as np
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import FunctionTransformer
import warnings
import requests

# Import from src
from src.data_preprocessing import DataPreprocessor
from src.feature_engineering import FeatureEngineer
from src.kmeans_model import MovieClusterer
from src.recommender import MovieRecommender

warnings.filterwarnings('ignore')

class MovieRecommendationSystem:
    def __init__(self, data_path, api_key=None):
        self.data_path = data_path
        self.api_key = api_key
        self.df = None
        self.features = None
        self.clusterer = None
        self.recommender = None
        
    def build_pipeline(self):
        """Build complete recommendation pipeline"""
        
        # Step 1: Load and preprocess data
        preprocessor = DataPreprocessor(self.data_path)
        self.df = preprocessor.load_data()
        self.df = preprocessor.clean_data()
        
        # Add missing columns if they don't exist
        if 'keywords' not in self.df.columns:
            self.df['keywords'] = '[]'
        if 'cast' not in self.df.columns:
            self.df['cast'] = '[]'
        if 'director' not in self.df.columns:
            self.df['director'] = '[]'
        if 'overview' not in self.df.columns:
            self.df['overview'] = 'No overview available'
        if 'genres' not in self.df.columns:
            self.df['genres'] = 'Drama'
        
        # Step 2: Feature engineering
        feature_engineer = FeatureEngineer(self.df)
        
        # Extract different feature sets with error handling
        try:
            genres_df = feature_engineer.extract_genres()
        except Exception as e:
            print(f"Warning: Could not extract genres: {e}")
            genres_df = pd.DataFrame(index=self.df.index)
        
        try:
            text_features = feature_engineer.create_text_features()
        except Exception as e:
            print(f"Warning: Could not create text features: {e}")
            from scipy.sparse import csr_matrix
            text_features = csr_matrix((len(self.df), 1))
        
        try:
            numeric_df = feature_engineer.extract_numeric_features()
        except Exception as e:
            print(f"Warning: Could not extract numeric features: {e}")
            numeric_df = pd.DataFrame(index=self.df.index)
        
        try:
            language_df = feature_engineer.extract_language_features()
        except Exception as e:
            print(f"Warning: Could not extract language features: {e}")
            language_df = None
        
        try:
            animation_df = feature_engineer.extract_animation_features()
        except Exception as e:
            print(f"Warning: Could not extract animation features: {e}")
            animation_df = None
        
        # Combine all features
        from scipy.sparse import hstack, csr_matrix
        
        features_to_combine = []
        
        if genres_df is not None and not genres_df.empty:
            features_to_combine.append(csr_matrix(genres_df.values))
        
        features_to_combine.append(text_features)
        
        if numeric_df is not None and not numeric_df.empty:
            features_to_combine.append(csr_matrix(numeric_df.values))
        
        if language_df is not None and not language_df.empty:
            features_to_combine.append(csr_matrix(language_df.values))
        
        if animation_df is not None and not animation_df.empty:
            features_to_combine.append(csr_matrix(animation_df.values))
        
        self.features = hstack(features_to_combine)
        
        # Step 3: Clustering with appropriate number of clusters
        n_clusters = min(10, max(2, len(self.df) // 20))
        self.clusterer = MovieClusterer(n_clusters=n_clusters)
        cluster_labels = self.clusterer.fit(self.features)
        
        # Add cluster labels to dataframe
        self.df['cluster'] = cluster_labels
        
        # Step 4: Initialize recommender
        self.recommender = MovieRecommender(
            self.df, 
            cluster_labels, 
            self.features
        )
        
        print("✅ Pipeline built successfully!")
        print(f"📊 Total movies: {len(self.df)}")
        print(f"🎯 Number of clusters: {len(np.unique(cluster_labels))}")
        
    def get_recommendations(self, movie_title=None, method='cluster', n=10, language=None, animation_only=False):
        """Get movie recommendations"""
        if method == 'cluster' and movie_title:
            return self.recommender.recommend_by_cluster(movie_title, n, language, animation_only)
        elif method == 'popularity':
            return self.recommender.recommend_by_popularity(n, language, animation_only)
        elif method == 'animation':
            return self.recommender.recommend_animation_movies(n, language)
        elif method == 'similar' and movie_title:
            return self.recommender.recommend_similar_movies(movie_title, n, language, animation_only)
        else:
            return pd.DataFrame()
    
    def get_movie_trailer(self, movie_title):
        """Get movie trailer from TMDB API"""
        if not self.api_key or self.api_key == "YOUR_API_KEY_HERE":
            return None
            
        try:
            search_url = f"https://api.themoviedb.org/3/search/movie?api_key={self.api_key}&query={movie_title}"
            response = requests.get(search_url)
            if response.status_code == 200:
                results = response.json().get('results', [])
                if results:
                    movie_id = results[0]['id']
                    trailer_url = f"https://api.themoviedb.org/3/movie/{movie_id}/videos?api_key={self.api_key}"
                    trailer_response = requests.get(trailer_url)
                    if trailer_response.status_code == 200:
                        videos = trailer_response.json().get('results', [])
                        for video in videos:
                            if video['type'] == 'Trailer' and video['site'] == 'YouTube':
                                return f"https://www.youtube.com/watch?v={video['key']}"
        except Exception as e:
            print(f"Error fetching trailer: {e}")
            return None
        return None
    
    def analyze_clusters(self):
        """Analyze cluster characteristics"""
        if 'cluster' not in self.df.columns:
            return pd.DataFrame()
        
        cluster_stats = self.df.groupby('cluster').agg({
            'title': 'count',
            'vote_average': 'mean',
            'popularity': 'mean',
            'runtime': 'mean'
        }).round(2)
        
        cluster_stats.columns = ['movie_count', 'avg_rating', 
                                 'avg_popularity', 'avg_runtime']
        
        return cluster_stats.sort_values('movie_count', ascending=False)