from flask import Blueprint, jsonify

feed_routes = Blueprint("feed", __name__)

@feed_routes.route("/feed", methods=["GET"])
def feed():
    return jsonify([
        {"user": "AlphaBot", "content": "Welcome to Alpha!"},
        {"user": "Chaitanya", "content": "Building something awesome!"}
    ])