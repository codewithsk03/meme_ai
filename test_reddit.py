import praw
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path=".env")   # 🔥 IMPORTANT

print("CLIENT:", os.getenv("REDDIT_CLIENT_ID"))
print("SECRET:", os.getenv("REDDIT_SECRET"))
print("AGENT:", os.getenv("REDDIT_USER_AGENT"))

reddit = praw.Reddit(
    client_id=os.getenv("REDDIT_CLIENT_ID"),
    client_secret=os.getenv("REDDIT_SECRET"),
    user_agent=os.getenv("REDDIT_USER_AGENT")
)

print("Testing Reddit API...")

try:
    for post in reddit.subreddit("popular").hot(limit=5):
        print("👉", post.title)

except Exception as e:
    print("❌ ERROR:", e)