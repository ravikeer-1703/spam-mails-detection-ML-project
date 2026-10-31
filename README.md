# Sentiment Analysis API
## Machine Learning Model Deployment Using FastAPI

### 1. Project Overview

The Sentiment Analysis API is a machine learning-based application that analyzes textual data and classifies the sentiment expressed in the text.

The project uses a Random Forest Classifier trained on text features extracted using TF-IDF (Term Frequency–Inverse Document Frequency). The trained model and TF-IDF vectorizer are saved as Pickle files and loaded into a FastAPI application for real-time predictions.

The API allows users to submit individual text inputs or multiple text records and receive sentiment predictions.

### 2. Project Objectives

- Develop a sentiment classification system using Machine Learning.
- Convert textual data into numerical features using TF-IDF.
- Train and deploy a Random Forest Classifier.
- Save and load trained ML models using Pickle.
- Build REST API endpoints using FastAPI.
- Validate user inputs using Pydantic.
- Support single and batch sentiment predictions.
- Manage configuration using environment variables.

### 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning and TF-IDF |
| Random Forest | Sentiment classification |
| Pickle | Model serialization |
| FastAPI | REST API development |
| Pydantic | Request validation |
| Python-dotenv | Environment variable management |
| Uvicorn | ASGI server |

### 4. Project Architecture

The project follows this workflow:

1. User submits text through an API request.
2. FastAPI receives and validates the input.
3. TF-IDF Vectorizer converts text into numerical features.
4. Random Forest Classifier processes the transformed features.
5. The model predicts the sentiment.
6. FastAPI returns the prediction as a JSON response.

### 5. Project Folder Structure

```text
Sentiment_Analysis/
│
├── main.py
├── models.py
├── .env
├── requirements.txt
│
├── models/
│   ├── random_forest.pkl
│   └── tfidf_vectorizer.pkl
│
└── README.md
```

### 6. Machine Learning Components

**A. TF-IDF Vectorizer**

TF-IDF converts textual data into numerical representations that machine learning algorithms can understand.

It assigns importance to words based on their frequency in a document and their occurrence across the entire collection of documents.

**B. Random Forest Classifier**

Random Forest is an ensemble learning algorithm that combines multiple decision trees to perform classification.

In this project, it predicts the sentiment category of the input text.

              precision    recall  f1-score   support

           0       0.99      0.99      0.99      1055
           1       0.98      0.98      0.98       372

    accuracy                           0.99      1427
   macro avg       0.99      0.99      0.99      1427
weighted avg       0.99      0.99      0.99      1427

**C. Pickle Model Serialization**

Pickle is used to save and load the trained Random Forest model and TF-IDF vectorizer.

Two separate files are maintained:
- `random_forest.pkl`
- `tfidf_vectorizer.pkl`

### 7. API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Home route |
| GET | `/health` | Check model and vectorizer status |
| POST | `/predict` | Predict sentiment for one text |
| POST | `/predict/batch` | Predict sentiment for multiple texts |

### 8. API Testing

The API can be tested using FastAPI Swagger documentation.

**Swagger URL:**

`http://127.0.0.1:8000/docs`

**Single Prediction Request:**

```json
{
    "text": "This movie is amazing and I really enjoyed it!"
}
```

**Example Response:**

```json
{
    "input_text": "This movie is amazing and I really enjoyed it!",
    "predicted_sentiment": "positive",
    "confidence": 0.9235
}
```

*Note: This is an illustrative response, not an actual measured model prediction.*

**Batch Prediction Request:**

```json
{
    "texts": [
        "This product is excellent",
        "I am very disappointed",
        "The experience was average"
    ]
}
```

### 9. Environment Configuration

The project uses a `.env` file to maintain model file paths.

```env
model_path=models/random_forest.pkl
tfidf_path=models/tfidf_vectorizer.pkl
```

Python-dotenv loads these variables into the application.

This keeps configuration separate from the application code.

### 10. Installation and Execution

**Step 1: Create a virtual environment**

```bash
python -m venv venv
```

**Step 2: Activate the environment (Windows)**

```bash
venv\Scripts\activate
```

**Step 3: Install dependencies**

```bash
pip install -r requirements.txt
```

**Step 4: Run the FastAPI application**

```bash
uvicorn main:app --reload
```

**Step 5: Open Swagger documentation**

```text
http://127.0.0.1:8000/docs
```

### 11. Key Features

- Real-time sentiment prediction.
- TF-IDF-based text feature extraction.
- Random Forest classification.
- Single text prediction.
- Batch text prediction.
- Confidence score using prediction probabilities.
- Model loading using Pickle.
- Environment-based configuration.
- Automatic request validation through Pydantic.
- Interactive API documentation through Swagger UI.

### 12. Future Enhancements

- Deploy the API using Docker.
- Add a frontend using Streamlit.
- Implement user authentication.
- Store prediction history in MySQL.
- Add model performance monitoring.
- Implement logging and exception tracking.
- Add model version management.
- Deploy the application on a cloud platform.

### 13. Conclusion

This project demonstrates the complete process of deploying a machine learning model as a REST API using FastAPI.

It combines Natural Language Processing, feature extraction, ensemble machine learning, model serialization, API development, and configuration management.

The project provides practical experience in integrating machine learning models with backend applications and creating production-oriented ML services.

### 14. Resume Description

**Sentiment Analysis API | Python, Scikit-learn, Random Forest, TF-IDF, FastAPI**

- Developed a sentiment classification system using a Random Forest Classifier and TF-IDF feature extraction.
- Serialized and integrated trained ML models using Pickle for efficient model loading.
- Built REST API endpoints using FastAPI for real-time single and batch sentiment predictions.
- Implemented Pydantic-based input validation and environment-based model configuration.
- Integrated prediction confidence scores and interactive API testing through Swagger UI.