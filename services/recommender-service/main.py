from fastapi import FastAPI
import pickle
from scipy.sparse import load_npz
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd
import numpy as np

app = FastAPI()

tfidf_matrix = None
news_map = None
id_to_index = None

@app.on_event("startup")
def load_models():
    global tfidf_matrix, news_map, id_to_index
    try:
        print("Loading models...")
        tfidf_matrix = load_npz("../../models/tfidf_matrix.npz")
        news_map = pd.read_pickle("../../models/news_map.pkl")
        
        # Create a quick lookup dictionary: NewsID -> Matrix Index
        id_to_index = {nid: idx for idx, nid in enumerate(news_map['news_id'])}
        
        print("✅ Models loaded!")
    except Exception as e:
        print(f"❌ Error loading models: {e}")

@app.get("/recommend")
def recommend(news_id: str, top_n: int = 5):
    if news_id not in id_to_index:
        return {"error": "News ID not found in model"}
    
    idx = id_to_index[news_id]
    
    # Calculate Similarity
    cosine_sim = cosine_similarity(tfidf_matrix[idx], tfidf_matrix).flatten()
    
    # Get top N indices (excluding self)
    similar_indices = cosine_sim.argsort()[::-1][1:top_n+1]
    
    recommendations = []
    for i in similar_indices:
        recommendations.append({
            "news_id": news_map.iloc[i]['news_id'],
            "title": news_map.iloc[i]['title'],
            "score": float(cosine_sim[i])
        })
    
    return {"input": news_id, "recommendations": recommendations}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=5002)