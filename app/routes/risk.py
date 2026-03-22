from fastapi import APIRouter
from app.services.nlp_service import analyze_news
from app.services.risk_engine import calculate_risk

router = APIRouter()

@router.post("/analyze-news")
def analyze(news: str):
    sentiment, keywords = analyze_news(news)
    risk, reasons = calculate_risk(sentiment, keywords)

    return {
        "sentiment": sentiment,
        "keywords": keywords,
        "risk": risk,
        "reasons": reasons
    }
from app.services.news_service import fetch_financial_news

@router.get("/live-risk")
def live_risk():
    news_list = fetch_financial_news()

    results = []

    for news in news_list[:5]:  # limit to 5
        sentiment, keywords = analyze_news(news)
        risk, reasons = calculate_risk(sentiment, keywords)

        results.append({
            "news": news,
            "risk": risk,
            "reasons": reasons
        })

    return results