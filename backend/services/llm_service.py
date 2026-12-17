import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Project directory
PROJECT_DIR = Path(__file__).resolve().parents[2]

# Load environment variables
load_dotenv(PROJECT_DIR / ".env")

# Read Gemini API key
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found. Check your .env file.")

# Initialize Gemini client
client = genai.Client(api_key=API_KEY)

# Select Gemini model
MODEL_NAME = "gemini-3.5-flash-lite"


def generate_answer(prompt):

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text
