def calculate_risk(sentiment, keywords):
    score = 0
    reasons = []

    # sentiment impact
    if sentiment < -0.6:
        score += 3
        reasons.append("Strong negative sentiment")
    elif sentiment < -0.2:
        score += 2
        reasons.append("Moderate negative sentiment")
    elif sentiment < 0:
        score += 1
        reasons.append("Slight negative sentiment")

    # keyword impact
    risk_words = ["default", "crisis", "inflation", "recession", "collapse"]

    for word in keywords:
        if word in risk_words:
            score += 2
            reasons.append(f"Keyword detected: {word}")

    # classification
    if score >= 4:
        risk = "HIGH"
    elif score >= 2:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    return risk, reasons