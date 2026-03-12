import streamlit as st
import feedparser

# --- 1. Define your Custom Categories & Keywords ---
CATEGORIES = {
    "Central Banks": ["FOMC", "MPC", "BoJ", "Riksbank", "Norges Bank", "RBA", "RBNZ", "HKMA", "Powell", "Lagarde", "Ueda"],
    "Currencies": ["GBPUSD", "EURUSD", "JPYUSD", "CADUSD", "NOKUSD", "SEKUSD", "AUDUSD", "NZDUSD", "Dollar", "Euro", "Yen"],
    "Metals": ["Gold", "Silver", "Copper", "Platinum", "XAU"],
    "Energy": ["Crude", "Oil", "WTI", "Brent"],
    "Equities": ["JPM", "C", "BAC", "WF", "MSFT", "GS", "MS", "Exxon", "Chevron"]
}

# --- 2. Public RSS Feeds (WSJ, CNBC, etc.) ---
FEEDS = {
    "WSJ Markets": "https://feeds.a.dj.com/rss/RSSMarketsMain.xml",
    "CNBC Finance": "https://search.cnbc.com/rs/search/combinedcms/view.xml?partnerId=wrss01&id=10000664",
    "Reuters Business": "https://seekingalpha.com/market_currents.xml" 
}

# --- 3. Build the UI Sidebar (Toggles) ---
st.sidebar.title("Filter by Interest")
active_keywords = []

# Create a toggle for each category
for category, keywords in CATEGORIES.items():
    if st.sidebar.checkbox(category, value=True): 
        active_keywords.extend([kw.lower() for kw in keywords])

# --- 4. Fetch and Display News ---
st.title("FICC & Equities Desk")
st.write("Click a headline to open the story.")

if not active_keywords:
    st.warning("Please select at least one filter from the sidebar menu.")
else:
    for source_name, feed_url in FEEDS.items():
        st.subheader(source_name)
        feed = feedparser.parse(feed_url)
        
        found_articles = False
        for entry in feed.entries[:25]: 
            headline = entry.title
            link = entry.link
            
            if any(keyword in headline.lower() for keyword in active_keywords):
                st.markdown(f"**[{headline}]({link})**")
                found_articles = True
                
        if not found_articles:
            st.write("*No recent matching stories from this source.*")
        st.divider()
