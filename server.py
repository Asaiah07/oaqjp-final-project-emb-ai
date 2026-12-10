"""Flask web application for IBM Watson emotion detection."""
import requests
from flask import Flask, render_template, request
from EmotionDetection import emotion_detector

app = Flask(__name__)


@app.route("/emotionDetector")
def detect_emotion():
    """Analyze the query text and return a readable result."""
    text = request.args.get("textToAnalyze", "")
    try:
        scores = emotion_detector(text)
    except (requests.RequestException, ValueError, KeyError, IndexError, TypeError):
        return "Emotion service unavailable. Please try again!", 502
    if scores["dominant_emotion"] is None:
        return "Invalid text! Please try again!"
    return (
        f"For the given statement, the system response is "
        f"'anger': {scores['anger']}, 'disgust': {scores['disgust']}, "
        f"'fear': {scores['fear']}, 'joy': {scores['joy']} and "
        f"'sadness': {scores['sadness']}. "
        f"The dominant emotion is {scores['dominant_emotion']}."
    )


@app.route("/")
def render_index_page():
    """Render the original IBM starter page."""
    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
