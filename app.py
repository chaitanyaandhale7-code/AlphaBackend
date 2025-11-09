from flask import Flask, request, jsonify
app = Flask(__name__)

@app.route("/")
def home():
    return "✅ Alpha backend is running!"

@app.route("/auth/signup", methods=["POST"])
def signup():
    data = request.json
    return jsonify({"message": "Signup successful", "user": data.get("username")})

@app.route("/feed", methods=["GET"])
def feed():
    return jsonify([
        {"user": "AlphaBot", "content": "Welcome to Alpha!"},
        {"user": "Chaitanya", "content": "Building something awesome!"}
    ])

if __name__ == "__main__":
    app.run(debug=True)