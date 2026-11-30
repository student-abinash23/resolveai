import os
import joblib
import numpy as np
from app.config import settings

class TicketPredictor:
    def __init__(self):
        self.category_model = None
        self.priority_model = None
        self._load_models()

    def _load_models(self):
        cat_path = os.path.join(settings.MODEL_DIR, "category_classifier.joblib")
        prio_path = os.path.join(settings.MODEL_DIR, "priority_classifier.joblib")

        if not os.path.exists(cat_path) or not os.path.exists(prio_path):
            from app.ml.train import train_models
            self.category_model, self.priority_model = train_models()
        else:
            self.category_model = joblib.load(cat_path)
            self.priority_model = joblib.load(prio_path)

    def predict(self, text: str):
        """
        Takes ticket text (title + description) and returns predicted
        category, priority, and confidence scores (0.0 to 1.0).
        """
        if not text or not text.strip():
            return {
                "category": "Software & Access",
                "priority": "Medium",
                "confidence_category": 0.50,
                "confidence_priority": 0.50
            }

        # Predict Category
        cat_probs = self.category_model.predict_proba([text])[0]
        cat_classes = self.category_model.classes_
        top_cat_idx = np.argmax(cat_probs)
        predicted_category = str(cat_classes[top_cat_idx])
        conf_category = float(cat_probs[top_cat_idx])

        # Predict Priority
        prio_probs = self.priority_model.predict_proba([text])[0]
        prio_classes = self.priority_model.classes_
        top_prio_idx = np.argmax(prio_probs)
        predicted_priority = str(prio_classes[top_prio_idx])
        conf_priority = float(prio_probs[top_prio_idx])

        # Security heuristic override
        lower_text = text.lower()
        if any(w in lower_text for w in ["ransomware", "trojan", "hacked", "stolen laptop", "lost laptop", "phishing wire"]):
            predicted_category = "Security"
            predicted_priority = "Critical"
            conf_priority = 0.99

        return {
            "category": predicted_category,
            "priority": predicted_priority,
            "confidence_category": round(conf_category, 4),
            "confidence_priority": round(conf_priority, 4)
        }

predictor = TicketPredictor()
