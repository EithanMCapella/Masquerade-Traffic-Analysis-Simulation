import pandas as pd
import numpy as np
from sklearn.cluster import KMeans

# Load data
df = pd.read_csv("timing_results.csv")

# Only use timing (attacker cannot see endpoint)
times = df["response_time_seconds"].values.reshape(-1, 1)

# Apply K-means clustering
kmeans = KMeans(n_clusters=2, random_state=42, n_init=10)
clusters = kmeans.fit_predict(times)

# Determine which cluster is fast vs slow
cluster_centers = kmeans.cluster_centers_.flatten()

# Smaller center = fast
fast_cluster = np.argmin(cluster_centers)
slow_cluster = np.argmax(cluster_centers)

predictions = []
for c in clusters:
    if c == fast_cluster:
        predictions.append("fast")
    else:
        predictions.append("slow")

# Ground truth mapping
true_labels = []
for endpoint in df["endpoint"]:
    if endpoint == "/payroll":
        true_labels.append("fast")
    else:
        true_labels.append("slow")

# Compute accuracy
correct = sum(p == t for p, t in zip(predictions, true_labels))
accuracy = correct / len(true_labels) * 100

print(f"K-Means Cluster Centers: {cluster_centers}")
print(f"K-Means Accuracy: {accuracy:.2f}%")