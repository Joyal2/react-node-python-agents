from dotenv import load_dotenv
import os
from openai import OpenAI

# Load variables from .env
load_dotenv()

# Initialize client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class ResearchAgent:
    def run(self, topic: str) -> str:
        """Fetch real research insights from GPT"""
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a helpful research assistant."},
                    {"role": "user", "content": f"Provide a concise research summary about {topic}."}
                ],
                max_tokens=300
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"⚠️ Error fetching research for {topic}: {str(e)}"
