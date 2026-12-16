import os
import sys
import json
import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)

# Support imports both as package (ml.train) and direct script execution
try:
    from ml.preprocess import clean_text
except ImportError:
    sys.path.append(os.path.dirname(os.path.abspath(__file__)))
    from preprocess import clean_text

def load_data(data_path_or_dir: str):
    """
    Loads dataset from data/ directory or specific CSV file.
    Supports benchmark datasets (e.g. WELFake, ISOT, Kaggle fake news).
    Handles column aliases, NaN values, text concatenation, and efficient sampling.
    """
    if os.path.isdir(data_path_or_dir):
        csv_files = [os.path.join(data_path_or_dir, f) for f in os.listdir(data_path_or_dir) if f.endswith('.csv')]
        if not csv_files:
            raise FileNotFoundError(f"No CSV dataset found in directory '{data_path_or_dir}'.")
        data_path = csv_files[0]
    else:
        data_path = data_path_or_dir

    if not os.path.exists(data_path):
        raise FileNotFoundError(f"Dataset file not found at '{data_path}'. Please place a dataset in data/.")
    
    df = pd.read_csv(data_path)
    print(f"Loaded dataset '{os.path.basename(data_path)}' with raw shape: {df.shape}")
    
    # Normalize column names to lowercase stripped strings
    column_mapping = {col: col.strip().lower() for col in df.columns}
    df = df.rename(columns=column_mapping)
    
    # Combine title and text if both exist for richer feature representation
    if 'title' in df.columns and 'text' in df.columns:
        df['text'] = df['title'].fillna('').astype(str) + " " + df['text'].fillna('').astype(str)
        text_col = 'text'
    else:
        text_col = None
        for candidate in ['text', 'content', 'statement', 'title', 'news', 'headline', 'article']:
            if candidate in df.columns:
                text_col = candidate
                break
        if text_col is None:
            text_col = df.columns[0]
        
    # Identify label column
    label_col = None
    for candidate in ['label', 'target', 'class', 'category', 'isfake', 'is_fake']:
        if candidate in df.columns:
            label_col = candidate
            break
    if label_col is None:
        label_col = df.columns[1] if len(df.columns) > 1 else df.columns[0]

    # Clean missing/NaN rows and stringify text
    df = df.dropna(subset=[text_col, label_col])
    df[text_col] = df[text_col].astype(str)
    
    # Efficient sampling for large benchmark datasets (>20,000 rows)
    if len(df) > 20000:
        print(f"Dataset size ({len(df):,} rows) exceeds 20,000 limit. Sampling 20,000 rows for fast, memory-efficient training.")
        df = df.sample(n=20000, random_state=42).reset_index(drop=True)

    print(f"Final preprocessed dataset shape: {df.shape} | Text col: '{text_col}', Label col: '{label_col}'")
    return df, text_col, label_col

def train_and_evaluate():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(base_dir, 'data')
    models_dir = os.path.join(base_dir, 'models')
    metrics_path = os.path.join(models_dir, 'metrics.json')
    
    os.makedirs(models_dir, exist_ok=True)
    
    print("--- Step 1: Loading Dataset ---")
    df, text_col, label_col = load_data(data_dir)
    
    print("--- Step 2: Preprocessing Text Data ---")
    df['clean_text'] = df[text_col].apply(clean_text)
    
    X = df['clean_text']
    y = df[label_col]
    
    # Train / Test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y if len(np.unique(y)) > 1 else None
    )
    print(f"Training samples: {len(X_train)} | Testing samples: {len(X_test)}")
    
    print("\n--- Step 3: Fitting TF-IDF Vectorizer (Training Data Only) ---")
    vectorizer = TfidfVectorizer(max_features=5000, ngram_range=(1, 2))
    
    # Fit vectorizer ONLY on training set
    X_train_tfidf = vectorizer.fit_transform(X_train)
    X_test_tfidf = vectorizer.transform(X_test)
    
    # Define models
    models = {
        'Naive Bayes': MultinomialNB(),
        'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42),
        'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1),
        'SVM': SVC(kernel='linear', probability=True, random_state=42)
    }
    
    model_metrics = {}
    model_predictions = {}
    best_f1 = -1.0
    best_model_name = None
    best_model_obj = None
    
    print("\n--- Step 4: Training & Evaluating Models (Accuracy, Precision, Recall, F1) ---")
    print("=" * 75)
    
    for name, model in models.items():
        model.fit(X_train_tfidf, y_train)
        y_pred = model.predict(X_test_tfidf)
        model_predictions[name] = y_pred
        
        acc = float(accuracy_score(y_test, y_pred))
        prec = float(precision_score(y_test, y_pred, average='weighted', zero_division=0))
        rec = float(recall_score(y_test, y_pred, average='weighted', zero_division=0))
        f1 = float(f1_score(y_test, y_pred, average='weighted', zero_division=0))
        
        model_metrics[name] = {
            'accuracy': round(acc, 4),
            'precision': round(prec, 4),
            'recall': round(rec, 4),
            'f1_score': round(f1, 4)
        }
        
        print(f"Model: {name:<20} | Acc: {acc:.4f} | Prec: {prec:.4f} | Rec: {rec:.4f} | F1: {f1:.4f}")
        
        if f1 > best_f1:
            best_f1 = f1
            best_model_name = name
            best_model_obj = model
            
    print("=" * 75)
    print("\nSUMMARY EVALUATION METRICS:")
    comparison_df = pd.DataFrame(model_metrics).T.sort_values(by='f1_score', ascending=False)
    print(comparison_df)
    
    # Calculate confusion matrix for best model
    best_preds = model_predictions[best_model_name]
    cm = confusion_matrix(y_test, best_preds).tolist()
    
    print(f"\n---> Selected Best Model: {best_model_name} (F1-Score: {best_f1:.4f})")
    print(f"Confusion Matrix ({best_model_name}): {cm}")
    
    # Export metrics to JSON
    metrics_data = {
        "models": model_metrics,
        "best_model": best_model_name,
        "best_model_f1": round(best_f1, 4),
        "confusion_matrix": cm
    }
    
    with open(metrics_path, 'w', encoding='utf-8') as f:
        json.dump(metrics_data, f, indent=4)
        
    print(f"[OK] Exported metrics to: {metrics_path}")
    
    # Save Model & Vectorizer Artifacts
    model_path = os.path.join(models_dir, 'best_model.joblib')
    vectorizer_path = os.path.join(models_dir, 'tfidf_vectorizer.joblib')
    
    joblib.dump(best_model_obj, model_path)
    joblib.dump(vectorizer, vectorizer_path)
    
    print(f"[OK] Saved best model to: {model_path}")
    print(f"[OK] Saved vectorizer to: {vectorizer_path}")

if __name__ == '__main__':
    train_and_evaluate()
