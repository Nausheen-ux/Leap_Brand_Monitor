import requests
import datetime

def get_youtube_mentions(api_key):
    search_query = "LeapScholar OR Leap Scholar"
    url = "https://www.googleapis.com/youtube/v3/search"

    params = {
        "part": "snippet",
        "q": search_query,
        "type": "video",
        "maxResults": 10,
        "order": "date",
        "publishedAfter": (datetime.datetime.utcnow() - datetime.timedelta(days=30)).isoformat("T") + "Z",
        "key": api_key
    }

    response = requests.get(url, params=params)

    if response.status_code != 200:
        print(f"Error fetching YouTube data: {response.status_code} - {response.text}")
        return []

    data = response.json().get("items", [])
    results = []

    for item in data:
        snippet = item["snippet"]
        text = f"{snippet['title']} - {snippet['description']}".strip()
        created_at = snippet.get("publishedAt")

        results.append({
            "platform": "YouTube",
            "text": text,
            "created_utc": created_at
        })

    return results
