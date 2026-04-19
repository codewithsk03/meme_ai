import praw
import random
import os
from dotenv import load_dotenv

load_dotenv()

REDDIT_CLIENT_ID = os.getenv("REDDIT_CLIENT_ID")
REDDIT_SECRET = os.getenv("REDDIT_SECRET")
REDDIT_USER_AGENT = os.getenv("REDDIT_USER_AGENT")


# ---------------------------
# 🔹 CLEAN TOPIC
# ---------------------------
def clean_topic(text):
    words = text.split()

    # remove very long words
    words = [w for w in words if len(w) < 15]

    # keep only first 3–4 words
    return " ".join(words[:4])


# ---------------------------
# 🔹 FILTER POSTS
# ---------------------------
def is_valid_post(title):
    if len(title) < 10:
        return False
    if len(title) > 100:
        return False
    if "http" in title.lower():
        return False
    return True


# ---------------------------
# 🔹 GET TRENDING TOPIC
# ---------------------------
def get_trending_topic():
    try:
        print("📡 Fetching Reddit trends...")

        reddit = praw.Reddit(
            client_id=REDDIT_CLIENT_ID,
            client_secret=REDDIT_SECRET,
            user_agent=REDDIT_USER_AGENT
        )

        # 🔥 Better subreddits (IMPORTANT)
        subreddits = ["memes", "funny", "dankmemes", "teenagers"]

        posts = []

        for sub in subreddits:
            for post in reddit.subreddit(sub).hot(limit=10):
                if is_valid_post(post.title):
                    posts.append(post.title)

        if not posts:
            raise Exception("No valid posts found")

        title = random.choice(posts)

        topic = clean_topic(title)

        print("🔥 Reddit Topic:", topic)

        return topic

    except Exception as e:
        print("❌ Reddit FAILED:", e)

        fallback = random.choice([
            "college life",
            "coding bugs",
            "exam stress",
            "gym motivation",
            "relationship problems",
            "late night thoughts"
        ])

        print("⚠️ Using fallback:", fallback)

        return fallback