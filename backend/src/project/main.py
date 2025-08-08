from uuid import uuid4
from nordigen import NordigenClient

def main():
    # Load token from .env file or pass secrets as a string
    client = NordigenClient(
        secret_id="id",
        secret_key="key"
    )
    # Generate token
    token_data = client.generate_token()
    print("Access Token:", token_data["access"])
    print("Refresh Token:", token_data["refresh"])

# You can now reuse token_data later or store it in a JSON/.env file



if __name__ == "__main__":
    main()