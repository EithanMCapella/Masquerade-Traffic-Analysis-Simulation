import requests
import time

BASE_URL = "http://127.0.0.1:5000"
API_KEY = "APIKEY12345"   # Authorized user's key

headers = {
    "X-API-Key": API_KEY,
    "Content-Type": "application/json"
}

# Scenario: The authorized User logs in, checks their account data and transfers funds to a friend
print("[Authorized User]")

# Step 1: View account information
print("\n[+] Requesting account data...")
response = requests.get(f"{BASE_URL}/account", headers=headers)

if response.status_code == 200:
    account_data = response.json()
    print("Account Data:", account_data)
else:
    print("Error:", response.status_code, response.text)
    exit()

time.sleep(1)

# Step 2: Transfer funds
print("\n[+] Transferring funds to trusted account...")
transfer_payload = {
    "to_account": "FRIEND001",
    "amount": 200
}

response = requests.post(
    f"{BASE_URL}/transfer",
    headers=headers,
    json=transfer_payload
)

if response.status_code == 200:
    print("Transfer Successful:", response.json())
else:
    print("Transfer Failed:", response.status_code, response.text)