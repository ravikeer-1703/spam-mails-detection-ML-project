import os
import pickle
from dotenv import load_dotenv


load_dotenv()

model_path = os.getenv('model_path')
tfidf_vectoriser_path = os.getenv('tfidf_path')

# ML model load: Random Forest Classifier
with open(model_path, 'rb') as model_open:
    ML_MODEL = pickle.load(model_open)


# Loading TFIDF Vectorizer
with open(tfidf_vectoriser_path, 'rb') as tfidf_load:
    TFIDF_VECTORIZER = pickle.load(tfidf_load)

