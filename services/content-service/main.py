from fastapi import FastAPI
import pandas as pd
import os

app = FastAPI()

# MIND Dataset Column Names (It has no headers)
MIND_COLUMNS = ['news_id', 'category', 'subcategory', 'title', 'abstract', 'url', 'title_entities', 'abstract_entities']

news_df = None

@app.on_event("startup")
def load_data():
    global news_df
    try:
        # Load small version or first 50k rows of large version for memory safety
        print("Loading MIND data...")
        data_path = "../../data/news.tsv"
        
        if os.path.exists(data_path):
            news_df = pd.read_csv(data_path, sep='\t', names=MIND_COLUMNS, index_col='news_id')
            news_df = news_df.fillna("")
            print(f"✅ Loaded {len(news_df)} news articles")
        else:
            print(f"❌ File not found: {data_path}")
            news_df = pd.DataFrame()
    except Exception as e:
        print(f"❌ Error loading data: {e}")

@app.get("/news")
def get_recent_news(limit: int = 20):
    if news_df is None or news_df.empty:
        return {"error": "No data loaded"}
    
    # Return top N articles
    sample = news_df.head(limit).reset_index()
    return {"articles": sample[['news_id', 'title', 'category', 'subcategory']].to_dict('records')}

@app.get("/news/{news_id}")
def get_article(news_id: str):
    if news_df is None or news_id not in news_df.index:
        return {"error": "News not found"}
    
    article = news_df.loc[news_id].to_dict()
    article['news_id'] = news_id
    return article

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=5001)