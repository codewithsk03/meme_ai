import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ---------------------------
# API KEYS
# ---------------------------
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

REDDIT_CLIENT_ID = os.getenv("REDDIT_CLIENT_ID")
REDDIT_SECRET = os.getenv("REDDIT_SECRET")
REDDIT_USER_AGENT = os.getenv("REDDIT_USER_AGENT")

# ---------------------------
# APP SETTINGS
# ---------------------------
APP_NAME = "AI Meme Intelligence Tool"

# ---------------------------
# DEFAULT FALLBACK TOPICS
# ---------------------------
FALLBACK_TOPICS = [
    "AI replacing jobs",
    "exam stress",
    "coding bugs",
    "gym motivation"
]