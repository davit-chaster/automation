import os
import requests
from dotenv import load_dotenv

load_dotenv()

shopify_store = os.getenv("shopify_store_name")
client_id = os.getenv("shopify_client_id")
client_secret = os.getenv("shopify_API_KEY")

# Local guard: make sure all 3 values actually loaded from .env
if not shopify_store or not shopify_store.endswith(".myshopify.com"):
    raise ValueError("shopify_store_name must end with .myshopify.com")
if not client_id or not client_secret:
    raise ValueError("Missing SHOPIFY_CLIENT_ID or SHOPIFY_CLIENT_SECRET in .env")

token_url = f"https://{shopify_store}/admin/oauth/access_token"

token_payload = {
    "grant_type": "client_credentials",
    "client_id": client_id,
    "client_secret": client_secret
}

try:
    token_response = requests.post(token_url, data=token_payload, timeout=15)
except requests.exceptions.Timeout as e:
    print(f"Timeout error: {e}")
except requests.exceptions.ConnectionError as e:
    print(f"Connection error: {e}")
except requests.exceptions.RequestException as e:
    print(f"Request error: {e}")
else:
    if token_response.status_code == 200:
        token_data = token_response.json()
        token = token_data["access_token"]
        print(f"Success! Token prefix: {token[:6]}...")
        print(f"Scopes: {token_data['scope']}")
        print(f"Expires in (seconds): {token_data['expires_in']}")
    else:
        print(f"Failed ({token_response.status_code}): {token_response.text}")
