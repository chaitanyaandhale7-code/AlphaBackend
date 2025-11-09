from flask import Blueprint, request, jsonify

auth_routes = Blueprint("auth", __name__)

@auth_routes.route("/auth/signup", methods=["POST"])
def signup():
    data = request.json
    return jsonify({
        "message": "Signup successful",
        "user": data.get("username")
    })