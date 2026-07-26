import os
import requests

HF_TOKEN = os.getenv("HF_TOKEN")

API_URL = "https://api-inference.huggingface.co/models/distilbert-base-uncased-finetuned-sst-2-english"

headers = {
    "Authorization": f"Bearer {HF_TOKEN}"
}


def analyze_text(text):
    response = requests.post(
        API_URL,
        headers=headers,
        json={"inputs": text},
        timeout=30
    )

    if response.status_code != 200:
        return {
            "label": "safe",
            "score": 0
        }

    result = response.json()[0]

    label = "injection" if result["label"] == "NEGATIVE" else "safe"

    return {
        "label": label,
        "score": round(result["score"] * 100, 2)
    }