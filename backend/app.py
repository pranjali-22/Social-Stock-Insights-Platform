# backend/app.py
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/trending')
def trending():
    # Sample trending data
    data = [
        {'ticker': 'AAPL', 'score': 0.9},
        {'ticker': 'TSLA', 'score': 0.85},
        {'ticker': 'GOOGL', 'score': 0.8}
    ]
    return jsonify(data)

if __name__ == '__main__':
    app.run(port=5000)