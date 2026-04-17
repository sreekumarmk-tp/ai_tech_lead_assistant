
import os
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "your-groq-key")

MODELS = [
    "llama-3.3-70b-versatile",
    "mixtral-8x7b-32768",
    "llama-3.1-8b-instant",
    "gemma2-9b-it",
    "llama-3.2-3b-preview"
]
