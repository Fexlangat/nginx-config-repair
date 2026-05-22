#!/usr/bin/env python3
"""Simple Flask backend. Runs on port 5000. nginx proxies /api/ here."""
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return jsonify({"service": "backend-api", "status": "running", "version": "1.0"})

@app.route('/health')
def health():
    return jsonify({"status": "healthy"}), 200

@app.route('/data')
def data():
    return jsonify({
        "records": [
            {"id": 1, "name": "alpha"},
            {"id": 2, "name": "beta"},
            {"id": 3, "name": "gamma"}
        ],
        "total": 3
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
