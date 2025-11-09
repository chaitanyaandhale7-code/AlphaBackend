from flask import Blueprint, jsonify

message_routes = Blueprint("messages", __name__)

@message_routes.route("/messages", methods=["GET"])
def messages():
    return jsonify([
        {"from": "AlphaBot", "text": "Welcome to your inbox!"},
        {"from": "Chaitanya", "text": "Let's build something big!"}
    ])