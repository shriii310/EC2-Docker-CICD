from flask import Flask, jsonify
from datetime import datetime, timezone

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "message": "EC2 Docker CI/CD Application is Running!",
        "status": "Healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "EC2-Docker-CICD"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)