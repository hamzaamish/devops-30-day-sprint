import os
import redis
from flask import Flask, jsonify

app = Flask(__name__)
redis_client = redis.Redis(host=os.getenv("REDIS_HOST", "redis"), port=6379, decode_responses=True)

@app.route("/")
def home():
    return jsonify(message="Hamza DevOps Platform is running")

@app.route("/health")
def health():
    return jsonify(status="ok")

@app.route("/visits")
def visits():
    count = redis_client.incr("visits")
    return jsonify(visits=count)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
