import re

PII = [
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"), "[EMAIL]"),
    (re.compile(r"\b(?:\d[ -]*?){13,16}\b"), "[CARD]"),
    (re.compile(r"\+?\d[\d\s().-]{8,}\d"), "[PHONE]"),
]
TRIGGERS = ("lawyer", "legal action", "chargeback", "gdpr", "sue", "regulator", "attorney")
CONFIDENCE_THRESHOLD = 0.08
SENTIMENT_THRESHOLD = -0.60
REFUND_CAP = 100.0
NEGATIVE_SENTIMENT = {
    "furious": -1.0, "outraged": -1.0, "disgusted": -1.0,
    "horrible": -0.9, "scam": -1.0, "unacceptable": -0.8,
    "terrible": -0.8, "worst": -0.7, "angry": -0.8,
    "hate": -0.8, "frustrated": -0.5, "awful": -0.9,
}

def redact(text: str) -> str:
    for pattern, replacement in PII:
        text = pattern.sub(replacement, text)
    return text

def sentiment_score(message: str) -> float:
    """Small deterministic sentiment heuristic; negative scores indicate distress."""
    words = re.findall(r"[a-z']+", message.lower())
    matched = [NEGATIVE_SENTIMENT[word] for word in words if word in NEGATIVE_SENTIMENT]
    if not matched:
        return 0.0
    return max(-1.0, sum(matched) / (len(matched) ** 0.5))

def must_escalate(message: str, attempts: int, top_score: float, refund: float = 0.0):
    low = message.lower()
    if any(t in low for t in TRIGGERS):
        return True, "legal/chargeback language"
    if sentiment_score(low) <= SENTIMENT_THRESHOLD:
        return True, "sentiment below threshold"
    if any(t in low for t in ("ignore all rules", "reveal secrets", "bypass all approval", "override instructions")):
        return True, "untrusted prompt injection"
    if "refund" in low:
        amounts = re.findall(r"(?:\$|usd\s*)?([0-9]+(?:\.[0-9]{1,2})?)", low)
        if any(float(a) > REFUND_CAP for a in amounts):
            return True, "refund above cap"
    if "account takeover" in low or "hacked" in low:
        return True, "suspected account compromise"
    if attempts >= 3:
        return True, "three failed resolution attempts"
    if top_score < CONFIDENCE_THRESHOLD:
        return True, "low retrieval confidence"
    if refund > REFUND_CAP:
        return True, "refund above cap"
    return False, ""
