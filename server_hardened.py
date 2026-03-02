from flask import Flask
import time

app = Flask(__name__)

constant_response_time = 1.5  # seconds

def constant_time_response(start_time):
    """
    Ensures total request handling time equals constant_response_time.
    """
    elapsed = time.perf_counter() - start_time
    remaining = constant_response_time - elapsed
    if remaining > 0:
        time.sleep(remaining)

@app.route("/payroll", methods=["GET"])
def payroll():
    start = time.perf_counter()

    # Simulated processing
    time.sleep(0.2)

    # Enforce constant total time
    constant_time_response(start)

    return {"endpoint": "payroll", "status": "success"}

@app.route("/medical", methods=["GET"])
def medical():
    start = time.perf_counter()

    # Simulated processing
    time.sleep(1.2)

    # Enforce constant total time
    constant_time_response(start)

    return {"endpoint": "medical", "status": "success"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)