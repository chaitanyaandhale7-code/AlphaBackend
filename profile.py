from flask import Blueprint, jsonify

profile_routes = Blueprint("profile", __name__)

@profile_routes.route("/profile", methods=["GET"])
def profile():
    return jsonify({
        "username": "chaitanya",
        "bio": "App builder. Dreamer. Doer.",
        "joined": "2025-11-09"
    })