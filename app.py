from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "status": "success",
        "message": "Hello, from a fully Dockerized Flask App!",
        "environment": os.getenv("ENVIRONMENT", "production")
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"})

if __name__ == "__main__":
    # Bind to 0.0.0.0 to accept connections from outside the container
    app.run(host="0.0.0.0", port=5000)
