# # utils/reddit_scraper.py

# import praw
# CLIENT_ID = "4DWv0p6lAAnS9CpIywFp-Q"
# CLIENT_SECRET = "urxs4KAJpLeTjHN6Edrl4NUWfM3fww"
# USER_AGENT = "LeapBrandMonitor by Admirable-Crazy5738"

# def get_reddit_mentions(query="LeapScholar", limit=100):
#     reddit = praw.Reddit(
#         client_id=CLIENT_ID,
#         client_secret=CLIENT_SECRET,
#         user_agent=USER_AGENT
#     )

#     posts = []
#     for submission in reddit.subreddit("all").search(query, sort="new", limit=limit):
#         if not submission.stickied:
#             posts.append(submission.title + " " + submission.selftext)
    
#     return posts

import praw

def get_reddit_mentions():
    reddit = praw.Reddit(
        client_id="4DWv0p6lAAnS9CpIywFp-Q",
        client_secret="urxs4KAJpLeTjHN6Edrl4NUWfM3fww",
        user_agent="leap_brand_monitor"
    )

    query = "LeapScholar OR Leap Scholar"
    results = []

    print("🔍 Fetching Reddit posts...")
    for post in reddit.subreddit("all").search(query, sort="new", time_filter="month", limit=50):
        text = f"{post.title} {post.selftext}".strip()

        print(f"➡️ Title: {post.title}")
        print(f"    Text: {post.selftext[:100]}...")  # Show a snippet

        # Apply filter
        if "leapscholar" not in text.lower() and "leap scholar" not in text.lower():
            print("❌ Skipping (no match in text)")
            continue

        print("✅ Added")
        results.append({
            "platform": "Reddit",
            "text": text,
            "created_utc": post.created_utc
        })

    print(f"Total filtered results: {len(results)}")
    return results
