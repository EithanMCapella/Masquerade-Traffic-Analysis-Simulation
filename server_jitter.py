from flask import Flask
import time
import random

app = Flask(__name__)

# This is honestly negligible, since the response time they have is so linearly separable
# We would need a big jitter for it the attacker models to be confused, but I leave this for future reference.
# From 0.4 and 0.7 we start to see degradation.
# This could serve as a possible strategy to mitigate.
enable_jitter = True 
jitter_range = 0.15    # Max jitter in seconds (± range)

def apply_delay(base_delay):
    """
    Applies base delay plus optional network jitter.
    """
    if enable_jitter:
        jitter = random.uniform(-jitter_range, jitter_range)
        total_delay = max(0, base_delay + jitter)
    else:
        total_delay = base_delay

    time.sleep(total_delay)
    return total_delay


@app.route("/payroll", methods=["GET"])
def payroll():
    actual_delay = apply_delay(0.2)
    return {
        "endpoint": "payroll",
        "status": "success",
        "actual_delay": round(actual_delay, 4)
    }


@app.route("/medical", methods=["GET"])
def medical():
    actual_delay = apply_delay(1.2)
    return {
        "endpoint": "medical",
        "status": "success",
        "actual_delay": round(actual_delay, 4)
    }


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)