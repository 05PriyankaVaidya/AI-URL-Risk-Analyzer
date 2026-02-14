import re

def calculate_risk(url):
    risk_score = 0
    
    # Check if URL uses IP address instead of domain
    if re.search(r"http[s]?://\d+\.\d+\.\d+\.\d+", url):
        risk_score += 30

    # Check for suspicious keywords
    suspicious_keywords = ["login", "verify", "update", "secure", "bank", "account"]
    
    for word in suspicious_keywords:
        if word in url.lower():
            risk_score += 10

    # Check for too many subdomains
    if url.count('.') > 3:
        risk_score += 20

    return risk_score


def classify_risk(score):
    if score >= 50:
        return "HIGH RISK"
    elif score >= 20:
        return "MEDIUM RISK"
    else:
        return "LOW RISK"


# User Input
url = input("Enter URL to analyze: ")

risk = calculate_risk(url)
classification = classify_risk(risk)

print("\n--- AI-Inspired URL Risk Analysis Report ---")
print(f"URL: {url}")
print(f"Risk Score: {risk}")
print(f"Risk Level: {classification}")
