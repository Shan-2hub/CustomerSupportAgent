from policy import SENTIMENT_THRESHOLD, must_escalate, sentiment_score

def test_low_sentiment_escalates_at_configured_threshold():
    message = "I am furious and this is unacceptable"
    assert sentiment_score(message) <= SENTIMENT_THRESHOLD
    assert must_escalate(message, 0, 0.9) == (True, "sentiment below threshold")

def test_refund_over_cap_is_detected_in_message():
    assert must_escalate("Please refund $250", 0, 0.9) == (True, "refund above cap")
