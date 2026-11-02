
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from application.model_load import ML_MODEL, TFIDF_VECTORIZER

app = FastAPI(
    title="Spam Mail Detection",
    description="Spam Mail Detection prediction using Random Forest and TF-IDF",
    version="1.0.0"
)


# Request schema
class SentimentInput(BaseModel):
    text: str = Field(
        min_length=1,
        max_length=10000,
        description="Enter mail for sentiment analysis"
    )


class BatchSentimentInput(BaseModel):
    texts: list[str] = Field(min_length=1, max_length=100)


# Home route
@app.get("/")
def home():
    return {"message": "Spam/Ham Analysis API is running"}


# Health check route
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "model_loaded": ML_MODEL is not None,
        "vectorizer_loaded": TFIDF_VECTORIZER is not None
        }


# Single prediction route
@app.post("/predict")
def predict_sentiment(data: SentimentInput):

    try:
        # Transform text using TF-IDF
        transformed_text = TFIDF_VECTORIZER.transform([data.text])

        # Predict sentiment
        prediction = ML_MODEL.predict(transformed_text)

        # Prediction probability
        probabilities = ML_MODEL.predict_proba(transformed_text)

        return {
            "input_text": data.text,
            "predicted_sentiment": "Spam" if prediction[0] == 1 else "Ham",
            "confidence": round(float(probabilities.max()), 4)
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Batch prediction route
@app.post("/predict/batch")
def batch_predict(data: BatchSentimentInput):

    try:
        transformed_text = TFIDF_VECTORIZER.transform(data.texts)
        predictions = ML_MODEL.predict(transformed_text)
      
        results = []

        for text, prediction in zip(data.texts, predictions):
            if prediction == 1:
                predicted_sentiment = 'Spam'
            else:
                predicted_sentiment = 'Ham'
            results.append({"input_text": text, "predicted_sentiment": str(predicted_sentiment)})

        return {"total_predictions": len(results), "results": results}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
