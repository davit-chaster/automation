import os
from dotenv import load_dotenv
import requests



environ = load_dotenv()
groq = os.getenv("GROQ_API")



if groq and groq.startswith("gsk_"):
    print("groq API is configured correctly")
else:
    raise ValueError("the key is not in right format")




product_name = input("Enter the product name: ")




post_url = "https://api.groq.com/openai/v1/chat/completions"

headers = {
    "authorization": f"Bearer {groq}",
    "content-type": "application/json"
}

payload = {

    "model": "openai/gpt-oss-120b",
    "messages": [{
        'role': "user",
        'content': f"Write the 2 sentence description for product: {product_name}. this will be used on shopify store. make sure to make it clear and appealing for reader"
    }]
}

try:
    post_response = requests.post(post_url, headers=headers, json=payload, timeout=2)


except requests.exceptions.Timeout as e:
    print(f"Timeout error occurred: {e}")
except requests.exceptions.ConnectionError as e:
    print(f"Connection error occurred: {e}")
except requests.exceptions.RequestException as e:
    print(f"An error occurred: {e}")
else:
    if post_response.status_code == 200:
        print(f"The message was sent succesfully with status code: {post_response.status_code}")
        response = post_response.json()
        print(f"your message: {payload['messages'][0]['content']} \n")
        print(f"AI response: {response['choices'][0]['message']['content']}")
    elif post_response.status_code == 401:
        raise ValueError("The key is not in right format")
    else:
        print(f"server returned unexpected error with status code: {post_response.status_code}")


