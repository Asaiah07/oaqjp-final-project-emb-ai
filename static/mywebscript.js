function RunSentimentAnalysis() {
    const input = document.getElementById("textToAnalyze").value;
    const output = document.getElementById("system_response");
    output.textContent = "Analyzing...";
    fetch("/emotionDetector?textToAnalyze=" + encodeURIComponent(input))
        .then(response => response.text())
        .then(text => { output.textContent = text; })
        .catch(() => { output.textContent = "Emotion service unavailable. Please try again!"; });
}
