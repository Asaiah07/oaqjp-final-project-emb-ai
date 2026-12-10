"""Send a sentence to the Watson NLP emotion prediction service."""
import requests


def emotion_detector(text_to_analyze):
    """Return the raw response body from the emotion prediction API."""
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
    return result.text
