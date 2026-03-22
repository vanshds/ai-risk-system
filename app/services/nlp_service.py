from transformers import pipeline

# load model once
sentiment_pipeline = pipeline("sentiment-analysis")

def analyze_news(text):
    result = sentiment_pipeline(text)[0]

    label = result['label']
    score = result['score']

    # convert to numeric
    sentiment = 1 if label == "POSITIVE" else -1

    keywords = []

    risk_words = ["inflation", "crisis", "default", "recession", "collapse"]

    for word in risk_words:
        if word in text.lower():
            keywords.append(word)

    return sentiment * score, keywords