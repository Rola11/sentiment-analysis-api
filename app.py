
from fastapi import FastAPI
from pydantic import BaseModel, Field
from transformers import pipeline


# 1. Model configuration
MODEL_NAME = "bhadresh-savani/distilbert-base-uncased-sentiment-sst2"
MODEL_PATH = "./model"

# 2. Create FastAPI application
app = FastAPI(
    title="Sentiment Analysis API",
    description="API for predicting positive and negative sentiment using DistilBERT",
    version="1.0.0"
)

# 3. Load the pretrained model
classifier = pipeline(
    task="sentiment-analysis",
    model=MODEL_PATH,
    tokenizer=MODEL_PATH,
    device=-1
)


# 4. Request schema
class PredictionRequest(BaseModel):
     text: str = Field(
        ...,
        min_length=1,
        description="Text to analyze for sentiment"
    )

# 5. GET model information
@app.get("/model_info")
def model_info():
    return {
        "model_name": MODEL_NAME,
        "task": "sentiment analysis"
    }



# 6. POST sentiment prediction
@app.post("/predict",
    summary="Predict text sentiment",
    description="Analyze text and return its sentiment and confidence score."
)
def predict(request: PredictionRequest):

    result = classifier(request.text)[0]

    return {
        "sentiment": result["label"],
        "confidence": round(float(result["score"]), 4)
    }
