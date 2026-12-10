"""Send a sentence to Watson NLP and format its emotion scores."""
import requests


def emotion_detector(text_to_analyze):
    """Return five emotion scores and the strongest predicted emotion."""
    endpoint = (
        'https://sn-watson-emotion.labs.skills.network/'
        'v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    )
    model_header = {
        'grpc-metadata-mm-model-id': 'emotion_aggregated-workflow_lang_en_stock'
    }
    document = {'raw_document': {'text': text_to_analyze}}
    result = requests.post(endpoint, json=document, headers=model_header, timeout=20)
    result.raise_for_status()
    emotion = result.json()['emotionPredictions'][0]['emotion']
    scores = {name: emotion[name] for name in
              ('anger', 'disgust', 'fear', 'joy', 'sadness')}
    scores['dominant_emotion'] = max(scores, key=scores.get)
    return scores
