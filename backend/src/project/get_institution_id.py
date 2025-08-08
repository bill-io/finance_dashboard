from nordigen import NordigenClient
import json
import os
import time

# Paths
TOKEN_FILE = "token.json"

# Your credentials
SECRET_ID = "id"
SECRET_KEY = "key"

# Step 1: Initialize client
client = NordigenClient(
    secret_id=SECRET_ID,
    secret_key=SECRET_KEY
)

def save_token(token_data):
    with open(TOKEN_FILE, "w") as f:
        json.dump(token_data, f)

def load_token():
    with open(TOKEN_FILE, "r") as f:
        return json.load(f)

def is_token_expired(token_data):
    """Checks if access token has expired"""
    current_time = int(time.time())
    token_expiry_time = token_data.get("access_expires_at", 0)
    return current_time >= token_expiry_time

# Step 2: Handle token loading and refreshing
if os.path.exists(TOKEN_FILE):
    token_data = load_token()

    # If token has an expiry timestamp, check it
    if is_token_expired(token_data):
        print("Access token expired. Attempting to refresh...")
        try:
            refreshed_token = client.exchange_token(refresh_token=token_data["refresh"])
            # Add new expiry timestamp
            refreshed_token["access_expires_at"] = int(time.time()) + refreshed_token["access_expires"]
            client.token_data = refreshed_token
            save_token(refreshed_token)
            print("Token refreshed.")
        except Exception as e:
            print("Could not refresh token. Generating new token...")
            token_data = client.generate_token()
            token_data["access_expires_at"] = int(time.time()) + token_data["access_expires"]
            client.token_data = token_data
            save_token(token_data)
    else:
        print("Access token still valid.")
        client.token_data = token_data
else:
    # No token file exists, generate new token
    print("No token file found. Generating new token...")
    token_data = client.generate_token()
    token_data["access_expires_at"] = int(time.time()) + token_data["access_expires"]
    client.token_data = token_data
    save_token(token_data)

# Step 3: Make API call (example)
try:
    institution_id = client.institution.get_institution_id_by_name(
        country="GR",
        institution="Revolut"
    )
    print("✅ Found Revolut in Greece:", institution_id)
except Exception as e:
    print("⚠️ Could not find Revolut in GR, trying LT instead...")
    try:
        institution_id = client.institution.get_institution_id_by_name(
            country="LT",
            institution="Revolut"
        )
        print("✅ Found Revolut in Lithuania:", institution_id)
    except Exception as e2:
        print("❌ Failed to find Revolut in both GR and LT")
        print(e2)
        exit(1)
