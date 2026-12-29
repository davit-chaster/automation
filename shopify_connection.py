import os
import requests
from dotenv import load_dotenv

loaded = load_dotenv()


groq =os.getenv("GROQ_API")
shopify_store = os.getenv("SHOPIFY_STORE_NAME")
shopify_secret = os.getenv("SHOPIFY_API_KEY")
shopify_client_id = os.getenv("SHOPIFY_CLIENT_ID")




Secret_URL = f"{shopify_store}/admin/oauth/access_token"

post_secret_url = f""


post_url = f"{shopify_store}/admin/api/2026-10/graphql.json"

headers = {

    "X-Shopify-Access-Token": shopify_secret,
    "Content-Type": "application/json"
}

payload = {
"query": """
{
products (first: 5){
    edges{
        node{
            id
            title
        }
    }
}
}
"""
}




response =  requests.post(post_url, headers=headers, json=payload, timeout=15)
data = response.json()


if "errors" in data:
    print(f"Error: {data['errors']}")
else:
    print(f"Request was successful: {data}")


    