# Final project verification

Implementation drafted with AI assistance. Review and understand the code before submitting any assessment. The original authenticated lab instructions and exact live test outputs have not been independently verified.

From the repository root in IBM Skills Network:

    python3 -m pip install -r requirements.txt
    python3 -m unittest test_local -v
    python3 -m unittest test_emotion_detection -v
    python3 -m pylint server.py
    python3 server.py

The local suite uses synthetic fixtures; it is not evidence of genuine Watson predictions. The live suite requires the IBM endpoint. Do not substitute mock output for live evidence. Open port 5000 using the lab's preview facility. Test "I think I am having fun" and capture the real successful result; then clear the input and capture "Invalid text! Please try again!".

For Tasks 2 and 3, the original root emotion_detection.py versions are preserved in commit cbafb6b8e32c3370e1b018fabadee287a3c60567 (raw response) and b57c901a6c6c8345516c3f988caa33d3a005272c (formatted). Task 4 onward uses the EmotionDetection package. Run the appropriate version in a separate checkout or lab copy to collect real evidence. The final package handles HTTP 400 and blank input. No assignment has been submitted.

Keep the Flask server local; do not expose it as a public production service.
