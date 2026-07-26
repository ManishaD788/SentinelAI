from transformers import pipeline

classifier = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

def analyze_text(text):
    result = classifier(text, truncation=True)[0]

    # Positive -> Safe
    # Negative -> Suspicious
    if result["label"] == "NEGATIVE":
        label = "injection"
    else:
        label = "safe"

    return {
        "label": label,
        "score": round(result["score"] * 100, 2)
    }