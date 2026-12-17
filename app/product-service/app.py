from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

PRODUCTS = [
    {"id": 1, "name": "DevOps Mechanical Keyboard", "price": 4999},
    {"id": 2, "name": "Linux Penguin Hoodie", "price": 1499},
    {"id": 3, "name": "Docker Whale Mug", "price": 499},
]

@app.route("/products")
def get_products():
    return jsonify(PRODUCTS)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
