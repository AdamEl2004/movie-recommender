import os
import zipfile

def download_tmdb_data():
    data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
    os.makedirs(data_dir, exist_ok=True)
    
    movies_path = os.path.join(data_dir, "tmdb_5000_movies.csv")
    credits_path = os.path.join(data_dir, "tmdb_5000_credits.csv")
    
    if os.path.exists(movies_path) and os.path.exists(credits_path):
        return
    
    os.system(f'kaggle datasets download -d tmdb/tmdb-movie-metadata -p {data_dir} --unzip')