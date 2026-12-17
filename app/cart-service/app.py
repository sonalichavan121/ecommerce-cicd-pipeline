import os, json
from flask import Flask, jsonify, request
from flask_cors import CORS
import redis

app = Flask(__name__)
CORS(app)
db = redis.Redis(host=os.getenv("REDIS_HOST", "redis"), port=6379, decode_responses=True)

@app.route("/cart", methods=["GET"])
def get_cart():
    items = db.lrange("cart", 0, -1)
    return jsonify([json.loads(i) for i in items])

@app.route("/cart", methods=["POST"])
def add_cart():
    db.rpush("cart", json.dumps(request.json))
    return jsonify({"status": "added"}), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
