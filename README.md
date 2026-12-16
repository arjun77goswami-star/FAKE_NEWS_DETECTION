# Fake News Detection System 📰🤖

**Academic Project Submission**

* **Student Name:** Arjun Nath Goswami
* **Roll No.:** 15
* **Domain:** Machine Learning & Natural Language Processing (NLP)
* **Frameworks:** Python, Scikit-Learn, NLTK, Flask, SQLite

---

## 📌 Project Overview

The **Fake News Detection System** is an end-to-end Machine Learning web application designed to classify news articles and headlines as either **"Likely Real"** or **"Likely Fake"**. 

It incorporates an automated NLP preprocessing pipeline, feature engineering via TF-IDF Vectorization, model selection across 4 algorithms (Naive Bayes, Logistic Regression, Random Forest, and SVM), persistence of model artifacts via `joblib`, and logging of all predictions in an **SQLite** database.

---

## 📁 Folder Structure

```
fake-news-detection/
│
├── data/
│   └── news.csv              # Training dataset containing labeled real (0) and fake (1) news
├── models/
│   ├── best_model.joblib     # Saved best-performing machine learning model
│   └── tfidf_vectorizer.joblib # Saved TF-IDF vectorizer fitted on training data
├── ml/
│   ├── preprocess.py         # NLP text cleaning, lowercasing, regex filtering, NLTK stopwords & stemming
│   ├── train.py              # ML pipeline: train-test split, vectorization, model comparison, artifact saving
│   └── predict.py            # Inference module loading saved model/vectorizer to predict on new input
├── database/
│   ├── db.py                 # SQLite database initializer and query helper functions
│   └── predictions.db        # SQLite database storing prediction logs and timestamps
├── templates/
│   └── index.html            # Frontend HTML layout for user interaction and prediction history
├── static/
│   └── style.css             # Custom dark glassmorphism CSS styling
├── app.py                    # Flask backend server handling web routes and API requests
└── requirements.txt          # Python dependencies
```

---

## ⚙️ Technical Architecture & Pipeline

1. **Text Preprocessing (`ml/preprocess.py`)**:
   - Lowercasing text
   - Removing URLs, HTML tags, numbers, and special characters via Regex
   - Removing English stopwords using `NLTK`
   - Stemming words using `PorterStemmer`

2. **Feature Extraction (`ml/train.py`)**:
   - `TfidfVectorizer` (Unigrams & Bigrams, `max_features=5000`)
   - Fitted **exclusively on training data (`X_train`)** to prevent data leakage.

3. **Model Benchmark & Selection**:
   - **Naive Bayes** (`MultinomialNB`)
   - **Logistic Regression** (`LogisticRegression`)
   - **Random Forest** (`RandomForestClassifier`)
   - **Support Vector Machine** (`SVC`)
   - Models are compared using **Weighted F1-Score**. The top-performing model and vectorizer are automatically serialized to the `models/` directory.

4. **Persistence & Database (`database/db.py`)**:
   - Every user prediction request is logged into `database/predictions.db` storing text, verdict, confidence percentage, model name, and timestamp.

---

## 🚀 Execution & Setup Instructions (Windows Command Prompt / PowerShell)

Follow these step-by-step instructions to run the project on Windows:

### Step 1: Clone / Navigate to Project Directory
```cmd
cd fake-news-detection
```

### Step 2: Create a Virtual Environment
```cmd
python -m venv .venv
```

### Step 3: Activate Virtual Environment
* **PowerShell**:
  ```powershell
  \.venv\Scripts\Activate.ps1
  ```
* **Command Prompt (cmd)**:
  ```cmd
  \.venv\Scripts\activate.bat
  ```

### ⚡ Quick 1-Click Launch (Recommended)
You can run this project from **any folder** completely **offline** without typing commands:
* Double-click **`run.bat`** (or right-click `run.ps1` -> *Run with PowerShell*).
* It will automatically initialize the environment, start the local server, and open `http://127.0.0.1:5000` in your default browser.

### 🔌 100% Offline Architecture
* **Trained ML Models:** Stored locally in `models/` (`best_model.joblib`, `tfidf_vectorizer.joblib`).
* **NLP Data:** NLTK stopwords bundled directly inside `data/nltk_data/` so no internet download is triggered.
* **Frontend Assets:** Custom CSS and Chart.js are hosted locally in `static/` (no CDN dependencies).
* **Database:** Embedded SQLite database in `database/predictions.db`.

### Step 4: Install Dependencies
```cmd
pip install -r requirements.txt
```

### Step 5: Train Machine Learning Models
Run the training script to preprocess the data, compare models, and save the best model & vectorizer:
```cmd
python ml/train.py
```

### Step 6: Launch the Flask Web Application
```cmd
python app.py
```

Open your browser and navigate to:
```
http://127.0.0.1:5000
```

---

## 🔬 API Endpoint Documentation

### `POST /predict`
* **Content-Type**: `application/json` or `application/x-www-form-urlencoded`
* **JSON Body**:
  ```json
  {
    "text": "Scientists discover ancient secret tower under pyramid"
  }
  ```
* **JSON Response**:
  ```json
  {
    "text": "Scientists discover ancient secret tower under pyramid",
    "prediction": "Likely Fake",
    "confidence": 64.22,
    "model_name": "MultinomialNB"
  }
  ```

---

## 👨‍🎓 Submitted By
* **Name**: Arjun Nath Goswami
* **Roll No.**: 15
