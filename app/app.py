from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy", "version": os.getenv("APP_VERSION", "1.0.0")}), 200

@app.route("/", methods=["GET"])
def index():
    return jsonify({
        "message": "Hello from k8s-aws-platform!",
        "env": os.getenv("APP_ENV", "dev"),
        "version": os.getenv("APP_VERSION", "1.0.0")
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
