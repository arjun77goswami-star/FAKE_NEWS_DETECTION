import os
import sys
import joblib
import numpy as np

# Ensure preprocess module can be imported
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from preprocess import clean_text

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, 'models', 'best_model.joblib')
VECTORIZER_PATH = os.path.join(BASE_DIR, 'models', 'tfidf_vectorizer.joblib')

_model = None
_vectorizer = None

def load_artifacts():
    """Loads the trained model and vectorizer from the models directory."""
    global _model, _vectorizer
    if _model is None or _vectorizer is None:
        if not os.path.exists(MODEL_PATH) or not os.path.exists(VECTORIZER_PATH):
            raise FileNotFoundError(
                f"Model or Vectorizer missing! Expected at '{MODEL_PATH}' and '{VECTORIZER_PATH}'. "
                "Please run 'python ml/train.py' first to train and save artifacts."
            )
        _model = joblib.load(MODEL_PATH)
        _vectorizer = joblib.load(VECTORIZER_PATH)

def extract_explanation_features(cleaned_text: str, features_vector, model, vectorizer, predicted_class, top_n: int = 5) -> list:
    """
    Extracts the top N most influential words from the input text for the predicted class.
    Handles LogisticRegression/SVM (coef_), NaiveBayes (feature_log_prob_), RandomForest (feature_importances_),
    and fallback to TF-IDF weights.
    """
    non_zero_indices = features_vector.nonzero()[1]
    if len(non_zero_indices) == 0:
        return []

    feature_names = vectorizer.get_feature_names_out()
    tfidf_weights = features_vector.toarray()[0]
    
    is_fake = str(predicted_class).lower() in ['1', 'fake', '1.0']
    scored_features = []

    # 1. Linear Models (Logistic Regression, Linear SVM)
    if hasattr(model, "coef_") and model.coef_ is not None:
        coefs = model.coef_[0]
        for idx in non_zero_indices:
            word = feature_names[idx]
            tfidf_val = tfidf_weights[idx]
            weight = coefs[idx] * tfidf_val if is_fake else -coefs[idx] * tfidf_val
            scored_features.append((word, weight))

    # 2. Naive Bayes (MultinomialNB)
    elif hasattr(model, "feature_log_prob_") and model.feature_log_prob_ is not None:
        log_probs = model.feature_log_prob_
        if len(log_probs) >= 2:
            # Difference between Fake (1) and Real (0) log probabilities
            log_prob_diff = log_probs[1] - log_probs[0]
            for idx in non_zero_indices:
                word = feature_names[idx]
                tfidf_val = tfidf_weights[idx]
                weight = log_prob_diff[idx] * tfidf_val if is_fake else -log_prob_diff[idx] * tfidf_val
                scored_features.append((word, weight))
        else:
            class_idx = 1 if is_fake else 0
            for idx in non_zero_indices:
                word = feature_names[idx]
                tfidf_val = tfidf_weights[idx]
                weight = log_probs[class_idx][idx] * tfidf_val
                scored_features.append((word, weight))

    # 3. Tree-based Models (Random Forest)
    elif hasattr(model, "feature_importances_") and model.feature_importances_ is not None:
        importances = model.feature_importances_
        for idx in non_zero_indices:
            word = feature_names[idx]
            tfidf_val = tfidf_weights[idx]
            weight = importances[idx] * tfidf_val
            scored_features.append((word, weight))

    # 4. Fallback: Highest TF-IDF weights
    else:
        for idx in non_zero_indices:
            word = feature_names[idx]
            tfidf_val = tfidf_weights[idx]
            scored_features.append((word, tfidf_val))

    # Sort by score descending and return top_n words
    scored_features.sort(key=lambda x: x[1], reverse=True)
    explanation_words = [word for word, score in scored_features[:top_n]]
    
    return explanation_words

def predict_news(text: str) -> dict:
    """
    Preprocesses input text, transforms it using the trained TF-IDF vectorizer,
    predicts using the best saved model, calculates confidence, and extracts
    top 5 explanation features.
    """
    if not text or not text.strip():
        return {
            'text': text,
            'prediction': 'Invalid Input',
            'confidence': 0.0,
            'model_name': 'None',
            'explanation_features': []
        }
        
    load_artifacts()
    
    cleaned_text = clean_text(text)
    tfidf_features = _vectorizer.transform([cleaned_text])
    
    raw_prediction = _model.predict(tfidf_features)[0]
    
    # Calculate confidence score percentage
    if hasattr(_model, "predict_proba"):
        probs = _model.predict_proba(tfidf_features)[0]
        confidence = float(np.max(probs) * 100)
    elif hasattr(_model, "decision_function"):
        decision = _model.decision_function(tfidf_features)[0]
        prob = 1 / (1 + np.exp(-abs(decision)))
        confidence = float(prob * 100)
    else:
        confidence = 100.0

    # Format prediction string
    pred_str = str(raw_prediction).lower()
    if pred_str in ['1', 'fake', '1.0']:
        prediction = 'Likely Fake'
    elif pred_str in ['0', 'real', '0.0']:
        prediction = 'Likely Real'
    else:
        prediction = f'Class ({raw_prediction})'

    model_name = type(_model).__name__

    # Extract top 5 explanation features
    explanation_features = extract_explanation_features(
        cleaned_text=cleaned_text,
        features_vector=tfidf_features,
        model=_model,
        vectorizer=_vectorizer,
        predicted_class=raw_prediction,
        top_n=5
    )

    return {
        'text': text,
        'prediction': prediction,
        'confidence': round(confidence, 2),
        'model_name': model_name,
        'explanation_features': explanation_features
    }

if __name__ == '__main__':
    sample_text = "Scientists discover secret pyramid energy generator underground."
    try:
        res = predict_news(sample_text)
        print("Sample Prediction Result with Explainable AI Features:")
        print(res)
    except FileNotFoundError as e:
        print("Note:", e)
