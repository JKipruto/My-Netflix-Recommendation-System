import pandas as pd
import os

file = "netflix_titles.csv"
if os.path.exists(file):
    print("File available")
    try:
        movie_df = pd.read_csv("netflix_titles.csv")
        print(movie_df["release_year"].describe())
        print(movie_df.info())
    except Exception as e:
        print(e)

else:
    raise FileNotFoundError
