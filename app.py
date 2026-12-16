import os
import sys
import json
from flask import Flask, render_template, request, jsonify

# Add project root to sys.path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(BASE_DIR)

from ml.predict import predict_news
from ml.fact_check import verify_claim
from database.db import save_prediction, get_history, get_total_predictions, init_db

app = Flask(__name__)

# Ensure SQLite DB is initialized on startup
init_db()

@app.route('/', methods=['GET'])
def index():
    """Renders the main verification page with recent prediction history."""
    history = get_history(limit=10)
    return render_template('index.html', history=history)

@app.route('/predict', methods=['POST'])
def handle_prediction():
    """
    Handles POST requests for fake news detection.
    Calls ML model prediction and Google Fact Check Tools API service.
    Saves predictions to SQLite database automatically.
    """
    text = ""
    if request.is_json:
        data = request.get_json() or {}
        text = data.get('text', '')
    else:
        text = request.form.get('news_text', '') or request.form.get('text', '')

    if not text or not text.strip():
        err_response = {'error': 'Please provide news text to analyze.'}
        if request.is_json:
            return jsonify(err_response), 400
        return render_template('index.html', error=err_response['error'], history=get_history(limit=10))

    try:
        # Run ML Prediction
        result = predict_news(text)
        
        # Query Fact-Check Service
        fact_check_result = verify_claim(text)
        result['fact_check'] = fact_check_result
        
        # Log & save to SQLite database
        save_prediction(
            text=result['text'],
            prediction=result['prediction'],
            confidence=result['confidence'],
            model_name=result['model_name']
        )
        
        if request.is_json:
            return jsonify(result)
        
        history = get_history(limit=10)
        return render_template('index.html', result=result, fact_check=fact_check_result, history=history)

    except Exception as e:
        error_msg = str(e)
        if request.is_json:
            return jsonify({'error': error_msg}), 500
        return render_template('index.html', error=error_msg, history=get_history(limit=10))

@app.route('/dashboard', methods=['GET'])
def dashboard():
    """
    Reads models/metrics.json, total predictions count, and recent prediction logs,
    passing them to dashboard.html.
    """
    metrics_path = os.path.join(BASE_DIR, 'models', 'metrics.json')
    metrics = {}
    
    if os.path.exists(metrics_path):
        with open(metrics_path, 'r', encoding='utf-8') as f:
            metrics = json.load(f)
            
    total_predictions = get_total_predictions()
    history = get_history(limit=50)
    
    if request.is_json:
        return jsonify({
            'metrics': metrics,
            'total_predictions': total_predictions,
            'history': history
        })
        
    return render_template(
        'dashboard.html',
        metrics=metrics,
        total_predictions=total_predictions,
        history=history
    )

@app.route('/api/history', methods=['GET'])
def api_history():
    """Returns JSON list of historical predictions."""
    history = get_history(limit=50)
    return jsonify(history)

if __name__ == '__main__':
    print("Starting Fake News Detection Flask Application...")
    app.run(host='0.0.0.0', port=5000, debug=True)
