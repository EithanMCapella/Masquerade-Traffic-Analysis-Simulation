from flask import Flask
import time

app = Flask(__name__)

@app.route("/payroll", methods=["GET"])
def payroll():
    time.sleep(0.2)  # Short delay
    return {"endpoint": "payroll", "status": "success"}

@app.route("/medical", methods=["GET"])
def medical():
    time.sleep(1.2)  # Longer delay
    return {"endpoint": "medical", "status": "success"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)