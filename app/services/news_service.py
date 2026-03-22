import requests

API_KEY = "81d4cc0d23b841069b8a0f245df066d3"

def fetch_financial_news():
    url = f"https://newsapi.org/v2/everything?q=bank OR inflation OR crisis OR default OR recession&language=en&apiKey={API_KEY}"
    
    response = requests.get(url)
    data = response.json()

    articles = []

    for article in data.get("articles", []):
        title = article["title"]

        # FILTER: only meaningful financial news
        if any(word in title.lower() for word in ["bank", "inflation", "crisis", "default", "recession"]):
            articles.append(title)

    return articles