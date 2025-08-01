# utils/fetch_reddit.py

import os
import praw
from datetime import datetime

# Optional: Load from environment variables if you've set them
REDDIT_CLIENT_ID = os.getenv("REDDIT_CLIENT_ID", "your_client_id")
REDDIT_CLIENT_SECRET = os.getenv("REDDIT_CLIENT_SECRET", "your_client_secret")
REDDIT_USER_AGENT = os.getenv("REDDIT_USER_AGENT", "Leap Brand Monitor")

def get_reddit_mentions(keyword="Leap Scholar", limit=10):
    reddit = praw.Reddit(
        client_id=REDDIT_CLIENT_ID,
        client_secret=REDDIT_CLIENT_SECRET,
        user_agent=REDDIT_USER_AGENT,
    )

    mentions = []
    for submission in reddit.subreddit("all").search(keyword, limit=limit, sort="new"):
        mentions.append({
            "platform": "Reddit",
            "text": submission.title + " " + submission.selftext,
            "created_utc": datetime.utcfromtimestamp(submission.created_utc).isoformat() + "Z"
        })

    return mentions
