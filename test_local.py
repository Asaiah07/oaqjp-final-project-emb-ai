"""Offline tests with explicitly synthetic Watson responses."""
import unittest
from unittest.mock import patch, Mock
import requests
from EmotionDetection import emotion_detector
from server import app


class TestLocal(unittest.TestCase):
    """Validate formatting, error handling and the Flask routes."""

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_format(self, post):
        """Synthetic fixture, not a real prediction."""
        post.return_value.status_code = 200
        post.return_value.json.return_value = {
            "emotionPredictions": [{"emotion": {
                "anger": 0.1, "disgust": 0.1, "fear": 0.1,
                "joy": 0.6, "sadness": 0.1
            }}]
        }
        self.assertEqual(emotion_detector("Example")["dominant_emotion"], "joy")

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_bad_request(self, post):
        """Verify null scores for HTTP 400."""
        post.return_value.status_code = 400
        self.assertTrue(all(value is None for value in emotion_detector("x").values()))

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_blank(self, post):
        """Blank text must not call Watson."""
        self.assertIsNone(emotion_detector(" ")["dominant_emotion"])
        post.assert_not_called()

    def test_page(self):
        """Original template loads."""
        self.assertEqual(app.test_client().get("/").status_code, 200)

    def test_blank_route(self):
        """Required blank input message."""
        response = app.test_client().get("/emotionDetector?textToAnalyze=")
        self.assertEqual(response.get_data(as_text=True), "Invalid text! Please try again!")

    @patch("server.emotion_detector")
    def test_service_failure(self, detector):
        """Network errors are not presented as predictions."""
        detector.side_effect = requests.ConnectionError()
        self.assertEqual(app.test_client().get("/emotionDetector?textToAnalyze=x").status_code, 502)

    @patch("server.emotion_detector")
    def test_result_route(self, detector):
        """Synthetic route output."""
        detector.return_value = {
            "anger": 0.1, "disgust": 0.1, "fear": 0.1,
            "joy": 0.6, "sadness": 0.1, "dominant_emotion": "joy"
        }
        response = app.test_client().get("/emotionDetector?textToAnalyze=Example")
        self.assertIn("The dominant emotion is joy.", response.get_data(as_text=True))


if __name__ == "__main__":
    unittest.main()
