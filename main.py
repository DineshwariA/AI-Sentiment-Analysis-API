from transformers import pipeline
from langchain_core.runnables import RunnableLambda
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

model_name = "distilbert-base-uncased-finetuned-sst-2-english"

classifier = pipeline("sentiment-analysis", model=model_name)

def analyze_sentiment(text):
    text = text.strip()

    if not text:
        raise ValueError("Text cannot be empty")

    result = classifier(text)[0]

    return {
        "text": text,
        "label": result["label"],
        "confidence": round(float(result["score"]), 4)
    }

sentiment_chain = RunnableLambda(analyze_sentiment)

app = FastAPI(title="AI Sentiment Analysis API")

class SentimentRequest(BaseModel):
    text: str

@app.get("/")
def home():
    return {"message": "Sentiment Analysis API is running"}

@app.post("/analyze")
def analyze(request: SentimentRequest):
    try:
        result = sentiment_chain.invoke(request.text)
        return result

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))