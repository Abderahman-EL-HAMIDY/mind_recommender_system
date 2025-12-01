import pandas as pd
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from scipy.sparse import save_npz
import os

# Create models directory
os.makedirs('../../models', exist_ok=True)

MIND_COLUMNS = ['news_id', 'category', 'subcategory', 'title', 'abstract', 'url', 'title_entities', 'abstract_entities']

print("Loading MIND data for training...")
try:
    # Read news.tsv
    df = pd.read_csv('../../data/news.tsv', sep='\t', names=MIND_COLUMNS)
    
    # Combine Title + Abstract for Content-Based Filtering
    df['text'] = df['title'].fillna('') + " " + df['abstract'].fillna('')
    
    print(f"Training on {len(df)} articles...")
    
    # TF-IDF (Baseline Model)
    tfidf = TfidfVectorizer(stop_words='english', max_features=50000)
    tfidf_matrix = tfidf.fit_transform(df['text'])
    
    print(f"Matrix shape: {tfidf_matrix.shape}")
    
    # Save Artifacts
    print("Saving models...")
    with open("../../models/vectorizer.pkl", "wb") as f:
        pickle.dump(tfidf, f)
        
    save_npz("../../models/tfidf_matrix.npz", tfidf_matrix)
    
    # Save ID mapping (Index -> News ID)
    df[['news_id', 'title']].to_pickle("../../models/news_map.pkl")
    
    print("✅ Training complete!")
    
except FileNotFoundError:
    print("❌ Error: ../../data/news.tsv not found. Please download MIND dataset.")