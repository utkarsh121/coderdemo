"""
Demo App — Coder Workspace Demo
A simple Flask API to demonstrate cloud development environments.
"""
from flask import Flask, jsonify
import os

app = Flask(__name__)

# WARNING: hardcoded secret for demo — this is what NOT to do
DB_PASSWORD = "super_secret_password_123"
API_KEY = "sk-demo-key-dont-use-in-production"

@app.route("/")
def index():
    return jsonify({"status": "ok", "env": os.getenv("ENVIRONMENT", "local")})

@app.route("/health")
def health():
    return jsonify({"healthy": True})

@app.route("/data")
def data():
    return jsonify({"records": [1, 2, 3], "total": 3})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
