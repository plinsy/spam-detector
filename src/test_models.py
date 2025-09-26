#!/usr/bin/env python3
"""
Spam Detector - Testing Script
==============================

This script allows testing the trained spam detection models with new emails.
It loads the exported models and provides an interactive interface for testing.

Features:
- Load and test multiple trained models
- Interactive email input
- Batch testing from file
- Performance comparison
- Confidence scoring

Author: Your Name
Date: September 2025
"""

import joblib
import json
import os
import sys
import re
import argparse
from datetime import datetime
import pandas as pd
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize


class SpamDetectorTester:
    """Class for testing spam detection models"""

    def __init__(self, models_dir="../models"):
        self.models_dir = models_dir
        self.models = {}
        self.vectorizer = None
        self.model_info = None

        # Initialize preprocessing tools
        self._init_nltk()

        # Load models and components
        self._load_models()

    def _init_nltk(self):
        """Initialize NLTK resources"""
        try:
            nltk.download("stopwords", quiet=True)
            nltk.download("punkt", quiet=True)
            self.stop_words = set(stopwords.words("english"))
            self.stemmer = PorterStemmer()
        except Exception as e:
            print(f"❌ Error initializing NLTK: {e}")
            raise

    def _load_models(self):
        """Load all trained models and components"""
        print("🔧 Loading trained models...")

        if not os.path.exists(self.models_dir):
            raise ValueError(f"Models directory not found: {self.models_dir}")

        # Load vectorizer
        vectorizer_path = os.path.join(self.models_dir, "tfidf_vectorizer.pkl")
        if os.path.exists(vectorizer_path):
            self.vectorizer = joblib.load(vectorizer_path)
            print("   ✅ TF-IDF vectorizer loaded")
        else:
            raise ValueError("TF-IDF vectorizer not found!")

        # Load model comparison data
        comparison_path = os.path.join(self.models_dir, "model_comparison.json")
        if os.path.exists(comparison_path):
            with open(comparison_path, "r", encoding="utf-8") as f:
                self.model_info = json.load(f)
            print("   ✅ Model information loaded")

        # Load all available models
        model_files = {
            "naive_bayes": "naive_bayes_model.pkl",
            "svm": "svm_model.pkl",
            "random_forest": "random_forest_model.pkl",
            "logistic_regression": "logistic_regression_model.pkl",
        }

        for model_key, filename in model_files.items():
            model_path = os.path.join(self.models_dir, filename)
            if os.path.exists(model_path):
                self.models[model_key] = joblib.load(model_path)
                model_name = (
                    self.model_info["models"][model_key]["name"]
                    if self.model_info
                    else model_key
                )
                print(f"   ✅ {model_name} loaded")

        if not self.models:
            raise ValueError("No trained models found!")

        print(f"✅ {len(self.models)} models loaded successfully")

    def preprocess_text(self, text):
        """
        Preprocess text using the same pipeline as training
        """
        # Convert to lowercase
        text = text.lower()

        # Remove non-alphabetic characters
        text = re.sub(r"[^a-zA-Z\s]", "", text)

        # Tokenize
        tokens = word_tokenize(text)

        # Remove stopwords and short words
        tokens = [
            word for word in tokens if word not in self.stop_words and len(word) > 2
        ]

        # Apply stemming
        tokens = [self.stemmer.stem(word) for word in tokens]

        return " ".join(tokens)

    def predict_email(self, email_text, model_key=None):
        """
        Predict if an email is spam using specified model or all models

        Args:
            email_text (str): The email text to classify
            model_key (str): Specific model to use, or None for all models

        Returns:
            dict: Prediction results
        """
        # Preprocess the text
        processed_text = self.preprocess_text(email_text)

        # Vectorize the text
        text_vector = self.vectorizer.transform([processed_text])

        results = {}

        # If specific model requested
        if model_key and model_key in self.models:
            model = self.models[model_key]
            prediction = model.predict(text_vector)[0]

            if hasattr(model, "predict_proba"):
                probabilities = model.predict_proba(text_vector)[0]
                prob_ham = probabilities[0] if prediction == "ham" else probabilities[1]
                prob_spam = (
                    probabilities[1] if prediction == "spam" else probabilities[0]
                )
                confidence = max(probabilities)
            else:
                prob_ham, prob_spam, confidence = 0.5, 0.5, 0.5

            model_name = (
                self.model_info["models"][model_key]["name"]
                if self.model_info
                else model_key
            )

            results[model_key] = {
                "model_name": model_name,
                "prediction": prediction,
                "is_spam": prediction == "spam",
                "probability_ham": float(prob_ham),
                "probability_spam": float(prob_spam),
                "confidence": float(confidence),
            }

        # Otherwise use all models
        else:
            for model_key, model in self.models.items():
                prediction = model.predict(text_vector)[0]

                if hasattr(model, "predict_proba"):
                    probabilities = model.predict_proba(text_vector)[0]
                    prob_ham = (
                        probabilities[0] if prediction == "ham" else probabilities[1]
                    )
                    prob_spam = (
                        probabilities[1] if prediction == "spam" else probabilities[0]
                    )
                    confidence = max(probabilities)
                else:
                    prob_ham, prob_spam, confidence = 0.5, 0.5, 0.5

                model_name = (
                    self.model_info["models"][model_key]["name"]
                    if self.model_info
                    else model_key
                )

                results[model_key] = {
                    "model_name": model_name,
                    "prediction": prediction,
                    "is_spam": prediction == "spam",
                    "probability_ham": float(prob_ham),
                    "probability_spam": float(prob_spam),
                    "confidence": float(confidence),
                }

        return {
            "email_text": email_text,
            "processed_text": processed_text,
            "predictions": results,
            "consensus": self._get_consensus(results),
        }

    def _get_consensus(self, predictions):
        """Get consensus prediction from multiple models"""
        spam_count = sum(1 for pred in predictions.values() if pred["is_spam"])
        total_count = len(predictions)

        consensus_spam = spam_count > total_count / 2
        confidence = (
            spam_count / total_count
            if consensus_spam
            else (total_count - spam_count) / total_count
        )

        return {
            "is_spam": consensus_spam,
            "prediction": "spam" if consensus_spam else "ham",
            "agreement": f"{spam_count}/{total_count} models predict SPAM",
            "confidence": confidence,
        }

    def interactive_test(self):
        """Interactive testing interface"""
        print("\n" + "=" * 70)
        print("🔍 INTERACTIVE SPAM DETECTOR TESTING")
        print("=" * 70)
        print("Enter email text to test (type 'quit' to exit)")
        print("Type 'examples' to see sample emails")
        print("Type 'models' to see available models")
        print("-" * 70)

        while True:
            try:
                user_input = input("\n📧 Enter email text: ").strip()

                if user_input.lower() == "quit":
                    print("👋 Goodbye!")
                    break

                elif user_input.lower() == "examples":
                    self._show_examples()
                    continue

                elif user_input.lower() == "models":
                    self._show_models()
                    continue

                elif not user_input:
                    print("⚠️  Please enter some text or 'quit' to exit")
                    continue

                # Make prediction
                results = self.predict_email(user_input)
                self._display_results(results)

            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"❌ Error: {e}")

    def _show_examples(self):
        """Show example emails for testing"""
        examples = [
            {
                "text": "Congratulations! You've won $1000! Call 555-0123 now to claim your prize!",
                "type": "SPAM Example",
            },
            {
                "text": "Hi John, don't forget about our meeting tomorrow at 2 PM. See you there!",
                "type": "HAM Example",
            },
            {
                "text": "URGENT: Your account will be suspended! Click here to verify immediately!",
                "type": "SPAM Example",
            },
            {
                "text": "Thanks for the great dinner last night. Looking forward to seeing you again soon!",
                "type": "HAM Example",
            },
            {
                "text": "FREE mobile phone! Reply STOP to opt out. Standard rates apply.",
                "type": "SPAM Example",
            },
        ]

        print("\n📋 Example emails you can test:")
        print("-" * 50)
        for i, example in enumerate(examples, 1):
            print(f"{i}. {example['type']}: {example['text']}")

    def _show_models(self):
        """Show available models and their performance"""
        if not self.model_info:
            print("⚠️  Model information not available")
            return

        print("\n🤖 Available Models:")
        print("-" * 60)
        print(f"{'Model':<25} {'Accuracy':<10} {'F1-Score':<10} {'Status'}")
        print("-" * 60)

        for model_key, info in self.model_info["models"].items():
            status = "✅ Loaded" if model_key in self.models else "❌ Not Found"
            print(
                f"{info['name']:<25} {info['accuracy']:<10.4f} {info['f1_score']:<10.4f} {status}"
            )

        best = self.model_info.get("best_model", {})
        if best:
            print(f"\n🏆 Best Model: {best['name']} (F1-Score: {best['f1_score']:.4f})")

    def _display_results(self, results):
        """Display prediction results in a formatted way"""
        print("\n" + "=" * 70)
        print("🎯 PREDICTION RESULTS")
        print("=" * 70)

        # Consensus result
        consensus = results["consensus"]
        status_emoji = "🚨" if consensus["is_spam"] else "✅"
        print(f"\n{status_emoji} CONSENSUS: {consensus['prediction'].upper()}")
        print(f"   Agreement: {consensus['agreement']}")
        print(f"   Confidence: {consensus['confidence']:.1%}")

        # Individual model results
        print(f"\n📊 Individual Model Predictions:")
        print("-" * 70)
        print(f"{'Model':<25} {'Prediction':<12} {'Confidence':<12} {'Spam Prob':<12}")
        print("-" * 70)

        for model_key, pred in results["predictions"].items():
            emoji = "🚨" if pred["is_spam"] else "✅"
            prediction_str = f"{emoji} {pred['prediction'].upper()}"
            print(
                f"{pred['model_name']:<25} {prediction_str:<20} {pred['confidence']:<12.1%} {pred['probability_spam']:<12.1%}"
            )

        # Text analysis
        print(f"\n📝 Text Analysis:")
        print(f"   Original length: {len(results['email_text'])} characters")
        print(f"   Processed length: {len(results['processed_text'])} characters")
        print(
            f"   Processed text: {results['processed_text'][:100]}{'...' if len(results['processed_text']) > 100 else ''}"
        )

    def batch_test_from_file(self, file_path, output_path=None):
        """Test multiple emails from a file"""
        print(f"📁 Testing emails from: {file_path}")

        try:
            # Read emails from file (assuming one email per line)
            with open(file_path, "r", encoding="utf-8") as f:
                emails = [line.strip() for line in f if line.strip()]

            print(f"📧 Found {len(emails)} emails to test")

            # Test each email
            results = []
            for i, email in enumerate(emails, 1):
                print(f"   Testing email {i}/{len(emails)}...", end="\r")
                result = self.predict_email(email)
                results.append(result)

            print(f"\n✅ Completed testing {len(emails)} emails")

            # Create summary
            spam_count = sum(1 for r in results if r["consensus"]["is_spam"])
            ham_count = len(results) - spam_count

            print(f"📊 Summary:")
            print(f"   🚨 Spam detected: {spam_count} emails")
            print(f"   ✅ Ham detected: {ham_count} emails")

            # Save results if output path provided
            if output_path:
                self._save_batch_results(results, output_path)

            return results

        except Exception as e:
            print(f"❌ Error reading file: {e}")
            return []

    def _save_batch_results(self, results, output_path):
        """Save batch test results to file"""
        output_data = []

        for result in results:
            consensus = result["consensus"]
            row = {
                "email_text": result["email_text"],
                "consensus_prediction": consensus["prediction"],
                "consensus_confidence": consensus["confidence"],
                "is_spam": consensus["is_spam"],
            }

            # Add individual model predictions
            for model_key, pred in result["predictions"].items():
                row[f"{model_key}_prediction"] = pred["prediction"]
                row[f"{model_key}_confidence"] = pred["confidence"]

            output_data.append(row)

        # Save as CSV
        df = pd.DataFrame(output_data)
        df.to_csv(output_path, index=False)
        print(f"💾 Results saved to: {output_path}")

    def test_single_email(self, email_text, model_key=None, verbose=True):
        """Test a single email (programmatic interface)"""
        result = self.predict_email(email_text, model_key)

        if verbose:
            self._display_results(result)

        return result


def main():
    """Main function with command line interface"""
    parser = argparse.ArgumentParser(description="Test spam detection models")
    parser.add_argument("--email", "-e", type=str, help="Single email text to test")
    parser.add_argument(
        "--file", "-f", type=str, help="File containing emails to test (one per line)"
    )
    parser.add_argument(
        "--output", "-o", type=str, help="Output file for batch test results"
    )
    parser.add_argument("--model", "-m", type=str, help="Specific model to use")
    parser.add_argument(
        "--models-dir",
        type=str,
        default="../models",
        help="Directory containing trained models",
    )
    parser.add_argument(
        "--interactive", "-i", action="store_true", help="Start interactive mode"
    )

    args = parser.parse_args()

    try:
        # Initialize tester
        tester = SpamDetectorTester(args.models_dir)

        if args.email:
            # Test single email
            tester.test_single_email(args.email, args.model)

        elif args.file:
            # Batch test from file
            tester.batch_test_from_file(args.file, args.output)

        elif args.interactive:
            # Interactive mode
            tester.interactive_test()

        else:
            # Default to interactive mode
            print("🚀 Welcome to Spam Detector Testing Tool")
            print("No specific arguments provided, starting interactive mode...")
            tester.interactive_test()

    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
