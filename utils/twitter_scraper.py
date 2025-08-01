# import requests

# def get_twitter_mentions():
#     BEARER_TOKEN = "AAAAAAAAAAAAAAAAAAAAAFN13QEAAAAAifrru50XkHfF6%2FuxZa8mEGAkRKA%3DRUdzoh2KAsVz0q62jOFLHFug4YOA4nf9OuuEgZJYrOi1sq2UHQ"

#     headers = {
#         "Authorization": f"Bearer {BEARER_TOKEN}"
#     }

#     query = '"LeapScholar" OR "Leap Scholar" lang:en -is:retweet'

#     url = f"https://api.twitter.com/2/tweets/search/recent?query={query}&max_results=10&tweet.fields=created_at"


#     params = {
#     "query": '"LeapScholar" OR "Leap Scholar" lang:en -is:retweet',
#     "max_results": 10,
#     "tweet.fields": "created_at"
# }

#     response = requests.get(url, headers=headers)

#     if response.status_code != 200:
#         print(f"Error: {response.status_code} - {response.text}")
#         return []

#     tweets = response.json().get("data", [])
#     results = []
#     for tweet in tweets:
#         results.append({
#             "platform": "Twitter",
#             "text": tweet["text"],
#             "created_utc": tweet["created_at"]
#         })

#     return results

import requests
from datetime import datetime, timedelta

def get_twitter_mentions():
    BEARER_TOKEN = "AAAAAAAAAAAAAAAAAAAAAFN13QEAAAAAifrru50XkHfF6%2FuxZa8mEGAkRKA%3DRUdzoh2KAsVz0q62jOFLHFug4YOA4nf9OuuEgZJYrOi1sq2UHQ"

    headers = {
        "Authorization": f"Bearer {BEARER_TOKEN}",
        "User-Agent": "leap_brand_monitor"
    }

    query = '"LeapScholar" OR "Leap Scholar" lang:en -is:retweet'
    start_time = (datetime.utcnow() - timedelta(days=3)).isoformat("T") + "Z"

    params = {
        "query": query,
        "max_results": 10,
        "tweet.fields": "created_at",
        "start_time": start_time
    }

    url = "https://api.twitter.com/2/tweets/search/recent"
    response = requests.get(url, headers=headers, params=params)

    if response.status_code != 200:
        print(f"❌ Error: {response.status_code} - {response.text}")
        return []

    tweets = response.json().get("data", [])
    results = []

    for tweet in tweets:
        results.append({
            "platform": "Twitter",
            "text": tweet["text"],
            "created_utc": tweet["created_at"]
        })

    return results
