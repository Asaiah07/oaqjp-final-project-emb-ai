"""Call IBM Watson NLP to predict emotions."""
import requests

EMOTIONS = ("anger", "disgust", "fear", "joy", "sadness")
ENDPOINT = (
    "https://sn-watson-emotion.labs.skills.network/"
    "v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
)
HEADERS = {
    "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
}


def emotion_detector(text_to_analyze):
    """Return emotion scores and the dominant emotion, or nulls for bad input."""
    if not isinstance(text_to_analyze, str) or not text_to_analyze.strip():
        return dict.fromkeys((*EMOTIONS, "dominant_emotion"))
    response = requests.post(
        ENDPOINT, json={"raw_document": {"text": text_to_analyze}},
        headers=HEADERS, timeout=20
    )
    if response.status_code == 400:
        return dict.fromkeys((*EMOTIONS, "dominant_emotion"))
    response.raise_for_status()
    emotion = response.json()["emotionPredictions"][0]["emotion"]
    scores = {name: emotion[name] for name in EMOTIONS}
    scores["dominant_emotion"] = max(scores, key=scores.get)
    return scores
