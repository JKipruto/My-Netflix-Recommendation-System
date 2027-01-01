import pandas as pd
import os
import mlflow
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import LabelBinarizer, OneHotEncoder, LabelEncoder, MultiLabelBinarizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.compose import ColumnTransformer

file = "clean_movie_dataset.csv"
if os.path.exists(file):
    print("File available")
    movie_df = pd.read_csv(file)

    with mlflow.start_run(run_name="Data preprocessing tracking"):
        pass
else:
    print("File not found")
