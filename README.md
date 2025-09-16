Movie Recommender System

A memory-efficient, item-based movie recommendation system built with Python. Users can enter a movie title and get top similar movies using a sparse matrix and cosine similarity.

Features

- Item-based recommendations using cosine similarity.
- Memory-efficient: Uses sparse matrices to handle large datasets.
- Fuzzy search: Users don’t need exact movie titles; partial names and typos are supported.
- Simple CLI interface: Run and get recommendations in the terminal.

Demo

Enter a movie title (or 'exit' to quit): Toy Story (1995)

Top 5 movies similar to 'Toy Story (1995)':
1. Star Wars: Episode IV - A New Hope (1977)
2. Jurassic Park (1993)
3. Raiders of the Lost Ark (1981)
4. Back to the Future (1985)
5. Toy Story 2 (1999)



# ⚙️ Installation  
- Clone the repo
git clone https://github.com/Abdul-Saboor1612/movie-recommender.git
cd movie-recommender

- Create and activate a virtual environment (optional):-
  
  - python3 -m venv venv
  - source venv/bin/activate  # Mac/Linux
  - venv\Scripts\activate     # Windows

- Install dependencies
pip install -r requirements.txt


📥 Download Dataset

- This project uses the MovieLens dataset which is not included in the repo due to file size limits.
- Please download the dataset manually:[ MovieLens Latest Dataset (small)](https://grouplens.org/datasets/movielens/latest/)
- Place the downloaded ratings.csv and movies.csv into the data/ folder.
