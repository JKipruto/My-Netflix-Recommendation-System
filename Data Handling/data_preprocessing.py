import pandas as pd
import os
from sklearn.preprocessing import OneHotEncoder, LabelEncoder, MultiLabelBinarizer
from sklearn.feature_extraction.text import TfidfVectorizer

file = "clean_movie_dataset.csv"
if os.path.exists(file):
    print("File available")
    movie_df = pd.read_csv(file)


else:
    print("File not found")
