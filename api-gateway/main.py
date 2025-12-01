from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

CONTENT_SERVICE_URL = "http://localhost:5001"
RECOMMENDER_SERVICE_URL = "http://localhost:5002"

@app.get("/")
def home():
    return {"message": "MIND Recommender API Gateway"}

@app.get("/news")
def get_news(limit: int = 50):
    try:
        response = requests.get(f"{CONTENT_SERVICE_URL}/news?limit={limit}")
        return response.json()
    except Exception as e:
        return {"error": str(e)}

@app.get("/news/{news_id}")
def get_single_news(news_id: str):
    try:
        response = requests.get(f"{CONTENT_SERVICE_URL}/news/{news_id}")
        return response.json()
    except Exception as e:
        return {"error": str(e)}

@app.get("/recommend")
def recommend(news_id: str):
    try:
        response = requests.get(f"{RECOMMENDER_SERVICE_URL}/recommend?news_id={news_id}")
        return response.json()
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=5000)