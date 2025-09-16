import pandas as pd
from recommender import ItemBasedRecommenderSparse
from rapidfuzz import process  

movies_path = './data/movies.csv'
ratings_path = './data/ratings.csv'

recommender = ItemBasedRecommenderSparse(movies_path, ratings_path)

# Create a list 
all_titles = recommender.movies['title'].tolist()

while True:
    user_input = input("\nEnter a movie title (or 'exit' to quit): ")
    if user_input.lower() == 'exit':
        break

    # Fuzzy match the input to find closest movie title
    closest_match, score, idx = process.extractOne(user_input, all_titles)
    
    print(f"\nTop 5 movies similar to '{closest_match}':")
    movie_id = recommender.movies.loc[recommender.movies['title'] == closest_match, 'movieId'].values[0]
    recommended = recommender.recommend_movies(movie_id, top_n=5)
    for i, movie in enumerate(recommended, 1):
        print(f"{i}. {movie}")
