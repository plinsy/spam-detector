#!/usr/bin/env python3
"""
Quick Test Script for Spam Detector
===================================

This script provides a simple way to test emails without training models.
It uses basic heuristics for demonstration purposes.

Author: Your Name
Date: September 2025
"""

import re
import os
import json
from datetime import datetime


class QuickSpamDetector:
    """Simple spam detector using basic heuristics"""

    def __init__(self):
        # Common spam keywords
        self.spam_keywords = [
            "free",
            "win",
            "winner",
            "congratulations",
            "prize",
            "money",
            "cash",
            "discount",
            "offer",
            "deal",
            "urgent",
            "click",
            "call",
            "now",
            "limited",
            "time",
            "guarantee",
            "amazing",
            "fantastic",
            "exclusive",
            "special",
            "selected",
            "approved",
            "$",
            "£",
            "loan",
            "credit",
            "account",
            "suspended",
            "verify",
            "immediately",
            "expire",
            "final",
            "notice",
            "act",
            "claim",
        ]

        # Ham (legitimate) indicators
        self.ham_indicators = [
            "meeting",
            "lunch",
            "dinner",
            "family",
            "friend",
            "mom",
            "dad",
            "thanks",
            "thank you",
            "please",
            "conference",
            "project",
            "appointment",
            "book",
            "weather",
            "weekend",
            "tomorrow",
            "tonight",
            "love",
            "miss",
            "help",
            "call back",
            "see you",
        ]

        # Spam patterns
        self.spam_patterns = [
            r"\b(won?|win)\s+\$?\d+",  # won $1000
            r"\b\d{5,}\b",  # phone numbers
            r"click\s+here",  # click here
            r"call\s+now",  # call now
            r"[£$]\d+",  # money amounts
            r"\b(free|FREE)\b",  # free (case sensitive)
            r"!!!+",  # multiple exclamations
            r"\b(urgent|URGENT)\b",  # urgent
        ]

    def calculate_spam_score(self, text):
        """Calculate spam probability based on heuristics"""
        text_lower = text.lower()
        score = 0.0

        # Check for spam keywords
        spam_count = sum(1 for keyword in self.spam_keywords if keyword in text_lower)
        score += spam_count * 0.1

        # Check for ham indicators (reduce spam score)
        ham_count = sum(
            1 for indicator in self.ham_indicators if indicator in text_lower
        )
        score -= ham_count * 0.05

        # Check for spam patterns
        pattern_count = sum(
            1
            for pattern in self.spam_patterns
            if re.search(pattern, text, re.IGNORECASE)
        )
        score += pattern_count * 0.15

        # Length factor (very short or very long messages are more likely spam)
        length = len(text)
        if length < 20 or length > 300:
            score += 0.1

        # Capital letters ratio
        if text.isupper():
            score += 0.2
        elif sum(1 for c in text if c.isupper()) / len(text) > 0.3:
            score += 0.1

        # Normalize score to 0-1 range
        score = max(0.0, min(1.0, score))

        return score

    def predict(self, text):
        """Predict if text is spam"""
        spam_score = self.calculate_spam_score(text)
        is_spam = spam_score > 0.5

        return {
            "text": text,
            "is_spam": is_spam,
            "prediction": "spam" if is_spam else "ham",
            "spam_score": spam_score,
            "confidence": spam_score if is_spam else (1.0 - spam_score),
        }

    def test_email(self, email_text):
        """Test a single email and display results"""
        result = self.predict(email_text)

        print(f"\n📧 Email: '{email_text[:60]}{'...' if len(email_text) > 60 else ''}'")

        if result["is_spam"]:
            print(
                f"🚨 SPAM detected (Score: {result['spam_score']:.2f}, Confidence: {result['confidence']:.1%})"
            )
        else:
            print(
                f"✅ HAM (legitimate) (Score: {result['spam_score']:.2f}, Confidence: {result['confidence']:.1%})"
            )

        return result


def main():
    """Main demonstration"""
    print("🚀 Quick Spam Detector Demo")
    print("=" * 50)
    print("This is a basic demo using simple heuristics.")
    print("For production use, train proper ML models.")
    print()

    detector = QuickSpamDetector()

    # Test emails
    test_emails = [
        # Spam examples
        "Congratulations! You won $1000! Call now!",
        "URGENT: Click here to verify your account immediately!",
        "FREE iPhone! Limited time offer! Act now!",
        "Amazing deal! 90% off everything! Don't miss out!",
        "You're a winner! Claim your £500 prize today!",
        # Ham examples
        "Hi mom, I'll be home for dinner tonight. Love you!",
        "Meeting at 3pm in conference room B tomorrow.",
        "Thanks for helping me with the project yesterday.",
        "The weather is perfect for a picnic this weekend.",
        "Don't forget about lunch with Sarah on Friday.",
    ]

    print("🧪 Testing sample emails:")
    print("-" * 50)

    spam_detected = 0
    ham_detected = 0

    for i, email in enumerate(test_emails, 1):
        result = detector.test_email(email)
        if result["is_spam"]:
            spam_detected += 1
        else:
            ham_detected += 1

    print(f"\n📊 Results Summary:")
    print(f"🚨 Spam detected: {spam_detected} emails")
    print(f"✅ Ham detected: {ham_detected} emails")
    print(f"📧 Total tested: {len(test_emails)} emails")

    # Interactive mode
    print(f"\n🎮 Interactive Mode (type 'quit' to exit):")
    print("-" * 50)

    while True:
        try:
            user_input = input("\n📧 Enter email text: ").strip()

            if user_input.lower() == "quit":
                print("👋 Goodbye!")
                break

            if not user_input:
                print("⚠️  Please enter some text")
                continue

            detector.test_email(user_input)

        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")


if __name__ == "__main__":
    main()
