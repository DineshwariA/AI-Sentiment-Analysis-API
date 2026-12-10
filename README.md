# AI Sentiment Analysis API

A lightweight AI-powered REST API that analyzes text and identifies whether the sentiment is positive or negative.

## Technologies Used
- Python
- Hugging Face Transformers
- DistilBERT
- LangChain
- FastAPI
- Pydantic
- Postman

## Model
`distilbert-base-uncased-finetuned-sst-2-english`

## Features
- Accepts text through a JSON request.
- Uses a Hugging Face sentiment analysis model.
- Processes input through a LangChain pipeline.
- Validates and trims input text.
- Returns sentiment label and confidence score.
- Supports positive and negative sentiment analysis.

## API Endpoint

**POST** `/analyze`

Request:
```json
{
  "text": "The training session was excellent"
}
```

Positive Response:
```json
{
  "text": "The training session was excellent",
  "label": "POSITIVE",
  "confidence": 0.9998
}
```

Negative Response:
```json
{
  "text": "The service was terrible and disappointing",
  "label": "NEGATIVE",
  "confidence": 0.9997
}
```

## Installation and Execution

1. Clone the repository.
2. Install dependencies:

   `pip install -r requirements.txt`

3. Start the API:

   `uvicorn main:app --reload`

4. Open the API documentation:

   `http://127.0.0.1:8000/docs`

## Testing

The API was tested using Postman with positive and negative sentiment requests. Both returned HTTP 200 responses.

## Project Structure

```text
AI-Sentiment-Analysis-API/
├── Postman/
│   └── Sentiment_Analysis_Collection.json
├── main.py
├── requirements.txt
├── positive_response.json
├── negative_response.json
└── .gitignore
```
