import requests
import random
import time
import csv
from datetime import datetime

BASE_URL = "http://127.0.0.1:5000"

ENDPOINTS = ["/payroll", "/medical"]

NUM_REQUESTS = 20

def main():
    results = []

    for i in range(NUM_REQUESTS):
        endpoint = random.choice(ENDPOINTS)
        url = BASE_URL + endpoint

        # Record request timestamp
        request_time = datetime.now()

        start_time = time.perf_counter()
        response = requests.get(url)
        end_time = time.perf_counter()

        response_time = end_time - start_time

        print(f"[{i+1}] {endpoint} | "
              f"Requested at: {request_time} | "
              f"Response time: {response_time:.4f} seconds")

        results.append([
            request_time.strftime("%Y-%m-%d %H:%M:%S.%f"),
            endpoint,
            round(response_time, 4)
        ])

        # Small random delay between requests
        time.sleep(random.uniform(0.2, 0.6))

    # Save to CSV
    with open("timing_results.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["request_time", "endpoint", "response_time_seconds"])
        writer.writerows(results)

    print("\nResults saved to timing_results.csv")

if __name__ == "__main__":
    main()