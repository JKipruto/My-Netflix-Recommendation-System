import pandas as pd
import os

file = "netflix_titles.csv"
if os.path.exists(file):
    print("File available")
    try:
        movie_df = pd.read_csv(file)
        movie_df = movie_df.drop("show_id", axis=1)
        columns = movie_df.columns
        print(columns)
        print(movie_df["duration"].describe())
        print(movie_df.info())
        duplicates = movie_df.duplicated().sum()
        print(f"Number of duplicates: {duplicates}")
        print(movie_df.isnull().sum().sum().sum())
        print(movie_df.shape)
        movie_df = movie_df.dropna(axis=0)
        print(movie_df.shape)
        print(movie_df.isnull().sum().sum())
        movie_df.to_csv("clean_movie_dataset.csv",
                        index=False, columns=movie_df.columns)
        year = movie_df.loc[movie_df["release_year"] < 2019]
        print(year.shape)
        print(movie_df["rating"].head())
    except Exception as e:
        print(e)

else:
    raise FileNotFoundError
