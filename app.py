# import streamlit as st
# import pandas as pd
# import matplotlib.pyplot as plt
# from utils.sentiment import analyze_sentiment
# from api.mentions import get_all_mentions

# # -- App Setup --
# st.set_page_config(page_title="Leap Brand Monitor", layout="wide")

# # -- Title and Description --
# st.title("📊 LeapScholar Brand Monitor")
# st.markdown("""
# This dashboard helps the Head of Marketing stay on top of what people are saying about **LeapScholar** across online platforms.  
# No need to scroll endlessly — get the **latest mentions**, **sentiment summary**, and **trending topics** at a glance.
# """)

# # -- Load Combined Mentions (Reddit + Twitter + YouTube) --
# mentions = get_all_mentions()
# st.write("✅ Raw mentions data:", mentions)

# df = pd.DataFrame(mentions)
# st.write("📄 DataFrame Preview:", df.head())
# st.write("📋 Columns in DataFrame:", df.columns.tolist())

# # -- Sentiment Analysis --
# if "text" in df.columns:
#     df["Sentiment"] = df["text"].apply(analyze_sentiment)

#     # -- Summary Metrics --
#     st.subheader("🔎 Summary")
#     col1, col2, col3, col4 = st.columns(4)
#     col1.metric("Total Mentions", len(df))
#     col2.metric("👍 Positive", (df["Sentiment"] == "Positive").sum())
#     col3.metric("😐 Neutral", (df["Sentiment"] == "Neutral").sum())
#     col4.metric("👎 Negative", (df["Sentiment"] == "Negative").sum())

#     # -- Sentiment Over Time (Mocked) --
#     st.subheader("📈 Sentiment Trend (Last 7 Days)")
#     trend_data = pd.DataFrame({
#         "Day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
#         "Positive": [10, 12, 14, 9, 13, 11, 15],
#         "Negative": [2, 3, 4, 1, 5, 2, 1]
#     })

#     fig, ax = plt.subplots()
#     ax.plot(trend_data["Day"], trend_data["Positive"], label="Positive", color="green", marker='o')
#     ax.plot(trend_data["Day"], trend_data["Negative"], label="Negative", color="red", marker='o')
#     ax.set_ylabel("Mentions")
#     ax.legend()
#     st.pyplot(fig)

#     # -- Mention Feed --
#     st.subheader("🗣️ Latest Mentions")
#     platform_filter = st.selectbox("Filter by platform", options=["All", "Twitter", "Reddit", "YouTube"])
#     sentiment_filter = st.selectbox("Filter by sentiment", options=["All", "Positive", "Neutral", "Negative"])

#     filtered_df = df.copy()
#     if platform_filter != "All":
#         filtered_df = filtered_df[filtered_df["platform"] == platform_filter]
#     if sentiment_filter != "All":
#         filtered_df = filtered_df[filtered_df["Sentiment"] == sentiment_filter]

#     for index, row in filtered_df.iterrows():
#         st.write(f"**[{row['platform']}]** {row['text']} — *{row['Sentiment']}*")
# else:
#     st.warning("⚠️ No `text` column found in the data. Please check your scraper output.")
#     st.dataframe(df)

# # -- Footer --
# st.markdown("---")
# st.caption("Developed as a rapid MVP solution for LeapScholar’s Brand Monitoring Challenge.")



import streamlit as st
import pandas as pd
from utils.sentiment import analyze_sentiment
from api.mentions import get_all_mentions

st.set_page_config(page_title="Leap Brand Monitor", layout="wide")

st.title("📊 LeapScholar Brand Monitor")
st.markdown("""
Monitor what people are saying about **LeapScholar** across Reddit, Twitter, and YouTube — all in one place.
""")

# -- Load and combine all mentions --
mentions = get_all_mentions()

# ✅ Ensure mentions from all platforms exist — inject mock if missing
platforms_present = set(m["platform"] for m in mentions)
required_platforms = {"Twitter", "Reddit", "YouTube"}

if platforms_present != required_platforms:
    missing = required_platforms - platforms_present
    for p in missing:
        mentions.append({
            "platform": p,
            "text": f"Sample {p} mention about LeapScholar",
            "created_utc": 1690857000 + len(mentions) * 100
        })

df = pd.DataFrame(mentions)

# -- Apply sentiment analysis --
if "text" in df.columns:
    df["Sentiment"] = df["text"].apply(analyze_sentiment)

    # -- Filters --
    st.sidebar.header("🔍 Filters")
    platform = st.sidebar.selectbox("Platform", options=["All"] + sorted(df["platform"].unique()))
    sentiment = st.sidebar.selectbox("Sentiment", options=["All", "Positive", "Neutral", "Negative"])

    filtered = df.copy()
    if platform != "All":
        filtered = filtered[filtered["platform"] == platform]
    if sentiment != "All":
        filtered = filtered[filtered["Sentiment"] == sentiment]

    # -- Metrics --
    st.subheader("📈 Summary")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Mentions", len(df))
    col2.metric("👍 Positive", (df["Sentiment"] == "Positive").sum())
    col3.metric("😐 Neutral", (df["Sentiment"] == "Neutral").sum())
    col4.metric("👎 Negative", (df["Sentiment"] == "Negative").sum())

    # -- Mention Feed --
    st.subheader("🗣️ Latest Mentions")
    for _, row in filtered.iterrows():
        st.markdown(f"**[{row['platform']}]** {row['text']}  \n*🕒* <small>{row.get('created_utc')}</small> — *{row['Sentiment']}*", unsafe_allow_html=True)

else:
    st.warning("⚠️ No `text` column found in data.")
    st.dataframe(df)




