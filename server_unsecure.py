from flask import Flask, request, jsonify

app = Flask(__name__)

# Hardcoded API key
VALID_API_KEY = "APIKEY12345"

# Function to verify API key
def require_api_key(func):
    def wrapper(*args, **kwargs):
        api_key = request.headers.get("X-API-Key")
        
        if api_key != VALID_API_KEY:
            return jsonify({
                "error": "Unauthorized",
                "message": "Invalid or missing API Key"
            }), 401
        
        return func(*args, **kwargs)
    
    # Prevent Flask routing issues
    wrapper.__name__ = func.__name__
    return wrapper


# Protected endpoint: View account data
@app.route("/account", methods=["GET"])
@require_api_key
def view_account():
    return jsonify({
        "account_id": "123456",
        "balance": 5000,
        "currency": "USD"
    })


# Protected endpoint: Transfer funds
@app.route("/transfer", methods=["POST"])
@require_api_key
def transfer_funds():
    data = request.get_json()
    
    return jsonify({
        "status": "success",
        "transferred_to": data.get("to_account"),
        "amount": data.get("amount")
    })


if __name__ == "__main__":
    app.run(debug=True)