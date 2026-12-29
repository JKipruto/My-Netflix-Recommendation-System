import pandas as pd
import os
from sklearn.preprocessing import OneHotEncoder
from sklearn.feature_extraction.text import TfidfVectorizer

file = "clean_movie_dataset.csv"
if os.path.exists(file):
    print("File available")

else:
    print("File not found")
