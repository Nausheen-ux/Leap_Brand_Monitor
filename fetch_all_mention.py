# import praw
# import requests
# import pandas as pd

# # ---------- 1. Reddit Scraper ----------
# def get_reddit_mentions():
#     reddit = praw.Reddit(
#         client_id="YOUR_CLIENT_ID",
#         client_secret="YOUR_CLIENT_SECRET",
#         user_agent="leap_brand_monitor"
#     )
#     query = "LeapScholar OR Leap Scholar"
#     results = []

#     for post in reddit.subreddit("all").search(query, sort="new", time_filter="month", limit=20):
#         text = f"{post.title} {post.selftext}".strip()
#         if "leapscholar" not in text.lower() and "leap scholar" not in text.lower():
#             continue
#         results.append({
#             "platform": "Reddit",
#             "text": text,
#             "created_utc": post.created_utc
#         })
#     return results

# # ---------- 2. NewsData.io Scraper ----------
# def get_news_mentions():
#     API_KEY = "YOUR_NEWSDATA_API_KEY"
#     url = f"https://newsdata.io/api/1/news?apikey={API_KEY}&q=leap+scholar&language=en"
#     response = requests.get(url)
    
#     if response.status_code != 200:
#         print(f"News API Error: {response.status_code} - {response.text}")
#         return []
    
#     articles = response.json().get("results", [])
#     results = []
#     for article in articles:
#         results.append({
#             "platform": "News",
#             "text": article.get("title", "") + "\n" + article.get("description", ""),
#             "created_utc": article.get("pubDate")
#         })
#     return results

# # ---------- 3. YouTube Scraper via SerpAPI ----------
# def get_youtube_mentions():
#     API_KEY = "YOUR_SERPAPI_KEY"
#     params = {
#         "engine": "youtube",
#         "search_query": "LeapScholar OR Leap Scholar",
#         "api_key": API_KEY
#     }
#     response = requests.get("https://serpapi.com/search", params=params)

#     if response.status_code != 200:
#         print(f"YouTube API Error: {response.status_code} - {response.text}")
#         return []

#     videos = response.json().get("video_results", [])
#     results = []
#     for video in videos:
#         results.append({
#             "platform": "YouTube",
#             "text": video.get("title", "") + "\n" + video.get("description", ""),
#             "created_utc": video.get("published_date")
#         })
#     return results

# # ---------- Merge All Mentions ----------
# def get_all_mentions():
#     reddit = get_reddit_mentions()
#     news = get_news_mentions()
#     youtube = get_youtube_mentions()

#     all_data = reddit + news + youtube
#     df = pd.DataFrame(all_data)
#     return df


# if __name__ == "__main__":
#     df = get_all_mentions()
#     if not df.empty:
#         print(df.head())
#         df.to_csv("all_mentions.csv", index=False)
#     else:
#         print("⚠️ No data fetched from any platform.")
