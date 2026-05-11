from flask import Flask, request, jsonify

app = Flask(__name__)

users = {}

@app.route("/")
def home():
    return "Qadri Platform 😎🔥"

@app.route("/register", methods=["POST"])
def register():
    data = request.json

    username = data.get("username")
    password = data.get("password")

    if username in users:
        return jsonify({"message": "User already exists"}), 400

    users[username] = password

    return jsonify({
        "message": "Registration successful 🔥"
    })

@app.route("/login", methods=["POST"])
def login():
    data = request.json

    username = data.get("username")
    password = data.get("password")

    if users.get(username) == password:
        return jsonify({
            "message": "Login successful 😎"
        })

    return jsonify({
        "message": "Invalid username or password"
    }), 401


@app.route("/download")
def download():
    return jsonify({
        "message": "Download page coming soon 📁"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)