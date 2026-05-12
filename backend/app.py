# backend/app.py
from flask import Flask, jsonify, request
from data_processing.semantic_tagging import semantic_tagging
from data_processing.sentiment_analysis import analyze_sentiment

app = Flask(__name__)

@app.route('/process_post', methods=['POST'])
def process_post():
    data = request.json
    text = data['text']
    tags = semantic_tagging(text)
    sentiment = analyze_sentiment(text)
    return jsonify({'tags': tags, 'sentiment': sentiment})

@app.route('/trending', methods=['GET'])
def get_trending():
    # Placeholder for trending tickers
    trending = [
        {'ticker': 'AAPL', 'score': 0.9},
        {'ticker': 'TSLA', 'score': 0.85}
    ]
    return jsonify(trending)

if __name__ == '__main__':
    app.run(debug=True)