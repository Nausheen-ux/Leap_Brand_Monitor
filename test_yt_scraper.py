from utils.fetch_youtube import get_youtube_mentions
import json

API_KEY = "AIzaSyC-JbLYwL-B0iKHvsQIvRHTUc7gHbCHte8"  # Replace this with your actual API key

data = get_youtube_mentions(API_KEY)
print(json.dumps(data, indent=2))
