from utils.reddit_scraper import get_reddit_mentions
import json

data = get_reddit_mentions()
print(json.dumps(data, indent=2))
