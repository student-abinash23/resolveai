import os
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from app.ml.dataset import IT_TICKET_TRAINING_DATA
from app.config import settings

def train_models():
    """Trains Category and Priority classifiers on IT ticket dataset and saves them."""
    texts = [item["text"] for item in IT_TICKET_TRAINING_DATA]
    categories = [item["category"] for item in IT_TICKET_TRAINING_DATA]
    priorities = [item["priority"] for item in IT_TICKET_TRAINING_DATA]

    os.makedirs(settings.MODEL_DIR, exist_ok=True)

    # 1. Category Classifier Pipeline
    category_pipeline = Pipeline([
        ('tfidf', TfidfVectorizer(ngram_range=(1, 2), stop_words='english', min_df=1)),
        ('clf', LogisticRegression(C=1.0, max_iter=500, random_state=42))
    ])
    category_pipeline.fit(texts, categories)
    cat_model_path = os.path.join(settings.MODEL_DIR, "category_classifier.joblib")
    joblib.dump(category_pipeline, cat_model_path)
    print(f"[ML Train] Saved Category model to: {cat_model_path}")

    # 2. Priority Classifier Pipeline
    priority_pipeline = Pipeline([
        ('tfidf', TfidfVectorizer(ngram_range=(1, 2), stop_words='english', min_df=1)),
        ('clf', LogisticRegression(C=1.0, max_iter=500, random_state=42))
    ])
    priority_pipeline.fit(texts, priorities)
    prio_model_path = os.path.join(settings.MODEL_DIR, "priority_classifier.joblib")
    joblib.dump(priority_pipeline, prio_model_path)
    print(f"[ML Train] Saved Priority model to: {prio_model_path}")

    return category_pipeline, priority_pipeline

if __name__ == "__main__":
    train_models()
