import os
import time
from dotenv import load_dotenv
from azure.ai.inference import ChatCompletionsClient
from azure.ai.inference.models import SystemMessage, UserMessage
from azure.core.credentials import AzureKeyCredential
from azure.core.exceptions import HttpResponseError

load_dotenv()

class GitHubChat:
    def __init__(self, token=None, model="gpt-4o"):
        # 1. Setup authentication
        self.token = token or os.environ.get("API_KEY")
        self.endpoint = "https://models.inference.ai.azure.com"
        self.default_model = model
        
        if not self.token:
            raise ValueError("GitHub Token not found! Set GITHUB_TOKEN env var.")

        self.client = ChatCompletionsClient(
            endpoint=self.endpoint,
            credential=AzureKeyCredential(self.token),
        )

    def ask(self, prompt, system_instruction="You are a helpful assistant.", model=None, retries=3):
        """Sends a prompt with built-in retry logic for rate limits."""
        target_model = model or self.default_model
        
        messages = [
            SystemMessage(content=system_instruction),
            UserMessage(content=prompt),
        ]

        for attempt in range(retries):
            try:
                response = self.client.complete(
                    messages=messages,
                    model=target_model,
                    temperature=0.7
                )
                return response.choices[0].message.content

            except HttpResponseError as e:
                # Catch Rate Limit (429) errors
                if e.status_code == 429 and attempt < retries - 1:
                    wait_time = 2 ** attempt  # 1s, 2s, 4s...
                    print(f"Rate limit hit. Retrying in {wait_time}s...")
                    time.sleep(wait_time)
                else:
                    return f"API Error: {e.message}"
            except Exception as e:
                return f"Unexpected Error: {str(e)}"