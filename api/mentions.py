# backend/api/mentions.py
# from utils.fetch_youtube import get_youtube_mentions
# from utils.twitter_scraper import get_twitter_mentions
# from utils.reddit_scraper import get_reddit_mentions

# def get_all_mentions():
#     mentions = []
#     mentions += get_twitter_mentions()
#     mentions += get_youtube_mentions()
#     mentions += get_reddit_mentions()  # optional
#     # Sort by created_utc descending
#     mentions.sort(key=lambda x: x['created_utc'], reverse=True)
#     return mentions



# backend/api/mentions.py
from utils.reddit_scraper import get_reddit_mentions
from utils.twitter_scraper import get_twitter_mentions
from utils.fetch_youtube import get_youtube_mentions
import os
from dotenv import load_dotenv

load_dotenv()
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")

def get_all_mentions():
    mentions = []

    reddit = get_reddit_mentions()
    print("Reddit mentions:", reddit)

    twitter = get_twitter_mentions()
    print("Twitter mentions:", twitter)

    youtube = get_youtube_mentions(YOUTUBE_API_KEY)
    print("YouTube mentions:", youtube)

    mentions += reddit
    mentions += twitter
    mentions += youtube

    mentions.sort(key=lambda x: x['created_utc'], reverse=True)
    return mentions


