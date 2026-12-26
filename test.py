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
headers= {
"Authorization" : f"Bearer {groq}"

}

if groq and groq.startswith("gsk_"):
    print("groq API is configured correctly")
else:
    raise ValueError("the key is not in right format")

response = requests.get(URL, headers=headers, timeout=10)
if response.status_code==200:
    print(f"{response} request was sent and delivered succesfully")
elif response.status_code==401:
    print("server rejected thhe key")
else:
    print(response.status_code + "unexpected error")