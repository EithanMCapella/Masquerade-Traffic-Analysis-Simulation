from flask import Flask, request, jsonify
import jwt
import datetime
from functools import wraps
import secrets

SECRET_KEY = secrets.token_hex(32)  # generates 64 hex characters = 32 bytes

app = Flask(__name__)


# Simulated user database
USERS = {
    "kirby": {
        "password": "poyo12345",
        "account_id": "123456",
        "balance": 5000
    }
}


# Login Endpoint
@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    user = USERS.get(username)

    if not user or user["password"] != password:
        return jsonify({"error": "Invalid credentials"}), 401

    # Create token valid for 2 hours
    token = jwt.encode({
        "username": username,
        "exp":  datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=2)
    }, SECRET_KEY, algorithm="HS256")

    return jsonify({"token": token})


# JWT Protection Decorator
def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get("Authorization")

        if not token:
            return jsonify({"error": "Token missing"}), 401

        try:
            decoded = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
            request.user = USERS[decoded["username"]]
        except jwt.ExpiredSignatureError:
            return jsonify({"error": "Token expired"}), 401
        except:
            return jsonify({"error": "Invalid token"}), 401

        return f(*args, **kwargs)

    return decorated


# Protected Account Route
@app.route("/account", methods=["GET"])
@token_required
def view_account():
    user = request.user
    return jsonify({
        "account_id": user["account_id"],
        "balance": user["balance"]
    })


# Protected Transfer Route
@app.route("/transfer", methods=["POST"])
@token_required
def transfer():
    user = request.user
    data = request.get_json()

    amount = data.get("amount", 0)

    if amount > user["balance"]:
        return jsonify({"error": "Insufficient funds"}), 400

    user["balance"] -= amount

    return jsonify({
        "status": "success",
        "remaining_balance": user["balance"]
    })


if __name__ == "__main__":
    app.run(debug=True)