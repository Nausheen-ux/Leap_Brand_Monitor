from utils.twitter_scraper import get_twitter_mentions
import json

data = get_twitter_mentions()
print(json.dumps(data, indent=2))
