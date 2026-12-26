import os
from dotenv import load_dotenv
import requests
load_dotenv()
environ = os.getenv("TEST_KEY")
groq= os.getenv("GROQ_API")

# if environ and environ.startswith("gsk_"):
#     print("The key is succesfully loaded inside .env file, but it still needs checking for authenticity")
# else:
#     raise ValueError("right key is not configured")
    
URL = "https://api.groq.com/openai/v1/models"

post_url="https://api.groq.com/openai/v1/chat/completions"

headers= {
"Authorization" : f"Bearer {groq}",
"content-type" : "application/json"

}
Payload = {
"model": "openai/gpt-oss-120b",
"messages": [{
    "role": "user",
    "content": "say hello to me"
}]

}
if groq and groq.startswith("gsk_"):
    print("groq API is configured correctly")
else:
    raise ValueError("the key is not in right format")

response = requests.get(URL, headers=headers, timeout=15)


# for i in response.json()['data']:
#     print(i['id'])


try:
   post_response = requests.post(post_url, headers=headers, json=Payload, timeout=2)

except requests.exceptions.Timeout as err:
    print(f"Timeout error occurred: {err}")
except requests.exceptions.NetworkError as err:
    print(f"Network error occurred: {err}")
except requests.exceptions.RequestException as err:
    print(f"An error occurred: {err}")
else:
    if post_response.status_code==200:
        print(f"{post_response} request was sent and delivered succesfully \n")
    elif post_response.status_code==401:
        print("server rejected thhe key")
    else:
        print(post_response)
        print(f"{post_response.status_code}: unexpected error")

data = post_response.json()

print(f"your message: {Payload['messages'][0]['content']}\n")
print(data['choices'][0]['message']['content'])
