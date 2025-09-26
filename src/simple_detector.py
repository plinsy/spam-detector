#!/usr/bin/env python3
"""
Simple Spam Detector - Easy to Use Interface
===========================================

A simplified interface for spam detection that automatically loads
the best performing model and provides easy prediction functions.

This is perfect for quick integration into other applications.

Author: Your Name
Date: September 2025
"""

import joblib
import os
import re
import warnings
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize

# Suppress warnings for cleaner output
warnings.filterwarnings("ignore")


class SimpleSpamDetector:
    """
    Simple, easy-to-use spam detector

    Usage:
        detector = SimpleSpamDetector()
        result = detector.predict("Your email text here")
        print(f"Is spam: {result['is_spam']}")
    """

    def __init__(self, models_dir="../models", model_name="random_forest"):
        """
        Initialize the spam detector

        Args:
            models_dir (str): Directory containing trained models
            model_name (str): Model to use ('random_forest', 'svm', 'naive_bayes', 'logistic_regression')
        """
        self.models_dir = models_dir
        self.model_name = model_name
        self.model = None
        self.vectorizer = None

        # Initialize preprocessing
        self._init_preprocessing()

        # Load model and vectorizer
        self._load_components()

    def _init_preprocessing(self):
        """Initialize NLTK preprocessing components"""
        try:
            nltk.download("stopwords", quiet=True)
            nltk.download("punkt", quiet=True)
            self.stop_words = set(stopwords.words("english"))
            self.stemmer = PorterStemmer()
        except Exception:
            # Fallback to basic preprocessing if NLTK fails
            self.stop_words = set(
                [
                    "the",
                    "a",
                    "an",
                    "and",
                    "or",
                    "but",
                    "in",
                    "on",
                    "at",
                    "to",
                    "for",
                    "of",
                    "with",
                    "by",
                ]
            )
            self.stemmer = None

    def _load_components(self):
        """Load the trained model and vectorizer"""
        # Load vectorizer
        vectorizer_path = os.path.join(self.models_dir, "tfidf_vectorizer.pkl")
        if not os.path.exists(vectorizer_path):
            raise FileNotFoundError(f"Vectorizer not found at {vectorizer_path}")

        self.vectorizer = joblib.load(vectorizer_path)

        # Load model
        model_path = os.path.join(self.models_dir, f"{self.model_name}_model.pkl")
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model not found at {model_path}")

        self.model = joblib.load(model_path)

    def _preprocess_text(self, text):
        """
        Preprocess text for prediction

        Args:
            text (str): Raw email text

        Returns:
            str: Preprocessed text
        """
        # Convert to lowercase
        text = text.lower()

        # Remove non-alphabetic characters
        text = re.sub(r"[^a-zA-Z\s]", "", text)

        # Basic tokenization if NLTK is not available
        if self.stemmer is None:
            # Simple word splitting and filtering
            words = text.split()
            words = [
                word for word in words if word not in self.stop_words and len(word) > 2
            ]
            return " ".join(words)

        # Full NLTK preprocessing
        try:
            tokens = word_tokenize(text)
            tokens = [
                word for word in tokens if word not in self.stop_words and len(word) > 2
            ]
            tokens = [self.stemmer.stem(word) for word in tokens]
            return " ".join(tokens)
        except Exception:
            # Fallback to simple preprocessing
            words = text.split()
            words = [
                word for word in words if word not in self.stop_words and len(word) > 2
            ]
            return " ".join(words)

    def predict(self, email_text):
        """
        Predict if an email is spam

        Args:
            email_text (str): The email text to classify

        Returns:
            dict: Prediction results with keys:
                - is_spam (bool): True if spam, False if ham
                - prediction (str): 'spam' or 'ham'
                - confidence (float): Confidence score (0-1)
                - probability_spam (float): Probability of being spam
                - probability_ham (float): Probability of being ham
        """
        if not email_text or not isinstance(email_text, str):
            raise ValueError("Email text must be a non-empty string")

        # Preprocess text
        processed_text = self._preprocess_text(email_text)

        # Vectorize
        text_vector = self.vectorizer.transform([processed_text])

        # Predict
        prediction = self.model.predict(text_vector)[0]

        # Get probabilities if available
        if hasattr(self.model, "predict_proba"):
            probabilities = self.model.predict_proba(text_vector)[0]
            # Ensure we have the right order (ham, spam)
            if prediction == "ham":
                prob_ham, prob_spam = probabilities[0], probabilities[1]
            else:
                prob_spam, prob_ham = probabilities[0], probabilities[1]
            confidence = max(probabilities)
        else:
            # Fallback if no probabilities available
            prob_spam = 0.7 if prediction == "spam" else 0.3
            prob_ham = 1.0 - prob_spam
            confidence = 0.7

        return {
            "is_spam": prediction == "spam",
            "prediction": prediction,
            "confidence": float(confidence),
            "probability_spam": float(prob_spam),
            "probability_ham": float(prob_ham),
            "original_text": email_text,
            "processed_text": processed_text,
        }

    def predict_batch(self, email_list):
        """
        Predict spam for multiple emails

        Args:
            email_list (list): List of email texts

        Returns:
            list: List of prediction results
        """
        results = []
        for email in email_list:
            try:
                result = self.predict(email)
                results.append(result)
            except Exception as e:
                # Add error result
                results.append(
                    {
                        "is_spam": False,
                        "prediction": "error",
                        "confidence": 0.0,
                        "probability_spam": 0.0,
                        "probability_ham": 0.0,
                        "original_text": email,
                        "error": str(e),
                    }
                )
        return results

    def is_spam(self, email_text):
        """
        Simple boolean check for spam

        Args:
            email_text (str): Email text to check

        Returns:
            bool: True if spam, False if not
        """
        try:
            result = self.predict(email_text)
            return result["is_spam"]
        except Exception:
            return False  # Default to ham if error

    def get_spam_score(self, email_text):
        """
        Get spam probability score

        Args:
            email_text (str): Email text to score

        Returns:
            float: Spam probability (0.0 to 1.0)
        """
        try:
            result = self.predict(email_text)
            return result["probability_spam"]
        except Exception:
            return 0.0  # Default to not spam if error


# Convenience functions for even simpler usage
def detect_spam(email_text, model_name="random_forest", models_dir="../models"):
    """
    Simple function to detect if an email is spam

    Args:
        email_text (str): Email text to check
        model_name (str): Model to use
        models_dir (str): Models directory

    Returns:
        bool: True if spam, False if not
    """
    detector = SimpleSpamDetector(models_dir, model_name)
    return detector.is_spam(email_text)


def get_spam_prediction(email_text, model_name="random_forest", models_dir="../models"):
    """
    Get full spam prediction with confidence

    Args:
        email_text (str): Email text to analyze
        model_name (str): Model to use
        models_dir (str): Models directory

    Returns:
        dict: Complete prediction results
    """
    detector = SimpleSpamDetector(models_dir, model_name)
    return detector.predict(email_text)


# Example usage and testing
def demo():
    """Demonstration of the SimpleSpamDetector"""
    print("🚀 Simple Spam Detector Demo")
    print("=" * 50)

    try:
        # Initialize detector
        detector = SimpleSpamDetector()
        print("✅ Spam detector loaded successfully")

        # Test emails
        test_emails = [
            "Congratulations! You won $1000! Call now!",
            "Hi John, let's meet for coffee tomorrow at 3pm",
            "URGENT: Click here to verify your account now!",
            "Thanks for dinner last night, it was great!",
            "FREE iPhone! Text STOP to opt out. Limited time!",
        ]

        print(f"\n📧 Testing {len(test_emails)} sample emails:")
        print("-" * 50)

        for i, email in enumerate(test_emails, 1):
            result = detector.predict(email)
            status = "🚨 SPAM" if result["is_spam"] else "✅ HAM"
            confidence = result["confidence"]

            print(f"{i}. {email[:40]}{'...' if len(email) > 40 else ''}")
            print(f"   {status} (Confidence: {confidence:.1%})")
            print()

        print("🎉 Demo completed successfully!")

    except Exception as e:
        print(f"❌ Error in demo: {e}")
        print("Make sure you have trained models in the '../models' directory")


if __name__ == "__main__":
    demo()
