# Containerized Sentiment Analysis API

## Project Overview

A sentiment analysis REST API built using FastAPI
and a pretrained DistilBERT model from Hugging Face.

The API classifies input text into:

- POSITIVE
- NEGATIVE

No additional model training is required.

## Model Information

- Model: bhadresh-savani/distilbert-base-uncased-sentiment-sst2
- Task: Sentiment Analysis
- Framework: Hugging Face Transformers
- Deep Learning Framework: PyTorch

## Technologies

- Python 3.11
- FastAPI
- Uvicorn
- Hugging Face Transformers
- PyTorch
- Docker

## Project Structure

sentiment-analysis-api/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
└── README.md

## API Endpoints

### 1. GET /model_info

Returns the model name and task.

Example response:

{
"model_name": "bhadresh-savani/distilbert-base-uncased-sentiment-sst2",
"task": "sentiment analysis"
}

### 2. POST /predict

Predicts the sentiment of the provided text.

Example request:

{
"text": "I really enjoyed this movie!"
}

Example response:

{
"sentiment": "POSITIVE",
"confidence": 0.9998
}

## Run Using Docker

### 1. Pull the Docker Image

docker pull rola1sultan/sentiment-analysis-api:1.0

### 2. Run the Container

docker run -d --name sentiment-api -p 8000:8000 rola1sultan/sentiment-analysis-api:1.0

### 3. Open API Documentation

http://localhost:8000/docs

## Build Locally

Clone or download the project.

Build the image:

docker build -t sentiment-analysis-api:1.0 .

Run the container:

docker run -d --name sentiment-api -p 8000:8000 sentiment-analysis-api:1.0

## Docker Hub

Image:
rola1sultan/sentiment-analysis-api:1.0

Docker Hub:
https://hub.docker.com/r/rola1sultan/sentiment-analysis-api

## Model Download

The pretrained model is downloaded from Hugging Face
during the Docker image build process.

It is stored inside the Docker image, so no model
download is required when starting the container.

## License

The selected Hugging Face model is published under
the Apache 2.0 license.
