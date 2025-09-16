import pandas as pd
from scipy.sparse import csr_matrix
from sklearn.neighbors import NearestNeighbors

class ItemBasedRecommenderSparse:
    def __init__(self, movies_path, ratings_path):
        self.movies = pd.read_csv(movies_path)
        self.ratings = pd.read_csv(ratings_path)

        top_users = self.ratings['userId'].value_counts().nlargest(5000).index
        top_movies = self.ratings['movieId'].value_counts().nlargest(5000).index
        ratings_small = self.ratings[
            self.ratings['userId'].isin(top_users) & self.ratings['movieId'].isin(top_movies)
        ]

        self.movie_user_matrix = ratings_small.pivot(
            index='movieId', columns='userId', values='rating'
        ).fillna(0)
       

        self.sparse_matrix = csr_matrix(self.movie_user_matrix.values)

        
        self.model = NearestNeighbors(metric='cosine', algorithm='brute')
        self.model.fit(self.sparse_matrix)

    def recommend_movies(self, movie_id, top_n=5):
        if movie_id not in self.movie_user_matrix.index:
            return "Movie not found."

        movie_idx = self.movie_user_matrix.index.get_loc(movie_id)
        distances, indices = self.model.kneighbors(
            self.sparse_matrix[movie_idx], n_neighbors=top_n + 1
        )

        recommended_ids = [
            self.movie_user_matrix.index[i] for i in indices.flatten() if i != movie_idx
        ][:top_n]

        return self.movies[self.movies['movieId'].isin(recommended_ids)]['title'].tolist()


