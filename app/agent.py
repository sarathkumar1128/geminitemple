from google import genai
from google.genai import types
import os
from dotenv import load_dotenv

load_dotenv()

class Agent:
    def __init__(self):
        self.client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
    
    def run(self, query):
        response = self.client.models.generate_content(
            model="gemini-2.5-flash",
            contents=query
        )
        return response.text

def create_agent():
    return Agent()
