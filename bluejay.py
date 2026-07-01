import feedparser

#Article lists to sort through the good ones.
postable_articles = []
flagged_articles = []

#RSS feed list for scraping.
RSS_FEEDS = [
    "https://krebsonsecurity.com/feed/",
    "https://feeds.feedburner.com/TheHackersNews",
    "https://www.bleepingcomputer.com/feed/",
    "https://www.darkreading.com/rss.xml",
    "https://www.securityweek.com/feed/",
    "https://www.schneier.com/feed/atom/",
    "https://www.infosecurity-magazine.com/rss/news/",
    "https://www.csoonline.com/feed/",
    "https://grahamcluley.com/feed/",
    "https://www.welivesecurity.com/en/rss/feed/",
    "https://www.helpnetsecurity.com/feed/",
    "https://googleprojectzero.blogspot.com/feeds/posts/default",
]

# Keywords that typically indicate an article is about a specific company/org being victim to a cyberattack. These articles will not be posted.
VICTIM_KEYWORDS = [
    "breach",
    "breached",
    "hacked",
    "data leak",
    "leaked data",
    "ransomware attack on",
    "confirms attack",
    "confirms breach",
    "suffers attack",
    "customer data exposed",
    "stolen data",
    "compromised accounts",
    "unauthorized access to",
]

#Checks if an article matches any keywords above and filters them.
def is_victim_article(title, summary):
    text = (title + " " + summary).lower()
    for keyword in VICTIM_KEYWORDS:
        if keyword in text:
            return True
    return False

#Goes to the internet and grabs each feed and pulls articles from it. 
for feed_url in RSS_FEEDS:
    feed = feedparser.parse(feed_url)

    for entry in feed.entries:
        title = entry.title
        link = entry.link
        summary = entry.get("summary", "")

#Sorting logic to determine if an article is postable or flagged.
for feed_url in RSS_FEEDS:
    feed = feedparser.parse(feed_url)

    for entry in feed.entries:
        title = entry.title
        link = entry.link
        summary = entry.get("summary", "")
        
        article = {"title": title, "link": link}

        if is_victim_article(title, summary):
            flagged_articles.append(article)
        else:
            postable_articles.append(article)

with open("articles_to_review.txt", "w") as f:
    f.write("=== POSTABLE ARTICLES ===\n\n")
    for article in postable_articles:
        f.write(article["title"] + "\n")
        f.write(article["link"] + "\n\n")

    f.write("=== FLAGGED ARTICLES ===\n\n")
    for article in flagged_articles:
        f.write(article["title"] + "\n")
        f.write(article["link"] + "\n\n")
