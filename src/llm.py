
import os
import sys

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


def create_llm():
    load_dotenv()

    api_key = os.getenv("GOOGLE_API_KEY")
    model_name = os.getenv("MODEL_NAME")

    if not api_key:
        print("Error: Google Gemini API key is missing!")
        sys.exit(1)

    if not model_name:
        print("Error: MODEL_NAME is missing!")
        sys.exit(1)

    return ChatGoogleGenerativeAI(
        model=model_name,
        google_api_key=api_key,
        temperature=0,
        max_retries=3,
        timeout=30
    )
