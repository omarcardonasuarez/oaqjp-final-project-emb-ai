"""Aplicación Flask para detección de emociones."""
import sys
import unittest

from flask import Flask, render_template, request

import test_emotion_detection
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detector")

@app.route("/emotionDetector")
def emot_detector():
    """Analiza el texto recibido y devuelve las emociones detectadas."""
    text_to_analyze = request.args.get("textToAnalyze")
    response = emotion_detector(text_to_analyze)

    if response["dominant_emotion"] is None:
        return "Invalid text! Please try again!"

    return (
        f"For the given statement, the system response is "
        f"'anger': {response['anger']}, "
        f"'disgust': {response['disgust']}, "
        f"'fear': {response['fear']}, "
        f"'joy': {response['joy']} and "
        f"'sadness': {response['sadness']}. "
        f"The dominant emotion is {response['dominant_emotion']}."
    )

@app.route("/")
def render_index_page():
    """Muestra la página principal."""
    return render_template("index.html")

def run_unit_tests():
    """Ejecuta las pruebas unitarias y devuelve True si todas pasan."""
    suite = unittest.defaultTestLoader.loadTestsFromModule(test_emotion_detection)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    return result.wasSuccessful()


if __name__ == "__main__":
    if not run_unit_tests():
        print("Las pruebas unitarias fallaron. La aplicación no se iniciará.")
        sys.exit(1)
    app.run(host="0.0.0.0", port=5000)
