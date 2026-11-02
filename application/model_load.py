
from pathlib import Path
import pickle

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Model paths
MODEL_PATH = BASE_DIR / "models" / "rfc_model.pkl"
TFIDF_PATH = BASE_DIR / "models" / "tfidf_vectorizer.pkl"

# Check model files
if not MODEL_PATH.exists():
    raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

if not TFIDF_PATH.exists():
    raise FileNotFoundError(f"Vectorizer not found: {TFIDF_PATH}")

# Load Random Forest model
with open(MODEL_PATH, "rb") as model_open:
    ML_MODEL = pickle.load(model_open)

# Load TF-IDF vectorizer
with open(TFIDF_PATH, "rb") as tfidf_load:
    TFIDF_VECTORIZER = pickle.load(tfidf_load)













# import os
# import pickle
# from dotenv import load_dotenv


# load_dotenv()

# MODEL_PATH = os.getenv('MODEL_PATH')
# TFIDF_PATH = os.getenv('TFIDF_PATH')


# # Check files
# if not MODEL_PATH.exists():
#     raise FileNotFoundError(f"Model file not found: {MODEL_PATH}")

# if not TFIDF_PATH.exists():
#     raise FileNotFoundError(f"TFIDF file not found: {TFIDF_PATH}")


# # ML model load: Random Forest Classifier
# with open(MODEL_PATH, 'rb') as model_open:
#     ML_MODEL = pickle.load(model_open)


# # Loading TFIDF Vectorizer
# with open(TFIDF_PATH, 'rb') as tfidf_load:
#     TFIDF_VECTORIZER = pickle.load(tfidf_load)

