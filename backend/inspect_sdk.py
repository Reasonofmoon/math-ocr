from google import genai
import os
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

print("Client attributes:")
print(dir(client))

try:
    print("\nClient.files attributes:")
    print(dir(client.files))
except:
    pass
