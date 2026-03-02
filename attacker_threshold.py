import pandas as pd
import numpy as np

# Load captured timing data
df = pd.read_csv("timing_results.csv")

# Extract response times
times = df["response_time_seconds"].values

# --- Attacker learns from data (unsupervised observation) ---
# Sort timings to visually inspect separation
sorted_times = np.sort(times)

# Choose threshold as midpoint between min and max
threshold = (sorted_times.min() + sorted_times.max()) / 2

print(f"Chosen threshold: {threshold:.4f} seconds\n")

# Predict labels using only timing
predictions = []

for t in times:
    if t < threshold:
        predictions.append("fast")
    else:
        predictions.append("slow")

# Map ground truth to categories (attacker does NOT use this for prediction)
true_labels = []
for endpoint in df["endpoint"]:
    if endpoint == "/payroll":
        true_labels.append("fast")
    else:
        true_labels.append("slow")

# Compute accuracy
correct = sum(p == t for p, t in zip(predictions, true_labels))
accuracy = correct / len(true_labels) * 100

print(f"Threshold Classifier Accuracy: {accuracy:.2f}%")