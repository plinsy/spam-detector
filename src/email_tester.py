#!/usr/bin/env python3
"""
Email Spam Tester - Interactive Tool
====================================

This script provides an easy way to test emails for spam detection.
It includes both heuristic-based detection and can be extended with ML models.

Usage:
    python email_tester.py
    python email_tester.py --email "Your email text here"
    python email_tester.py --file emails.txt

Author: Your Name
Date: September 2025
"""

import argparse
import os
import sys
import re
from datetime import datetime

# Import our quick detector
from quick_test import QuickSpamDetector


class EmailSpamTester:
    """Enhanced email spam tester with multiple options"""

    def __init__(self):
        self.detector = QuickSpamDetector()
        self.test_history = []

    def test_single_email(self, email_text, show_details=True):
        """Test a single email"""
        result = self.detector.predict(email_text)
        self.test_history.append(result)

        if show_details:
            self._display_result(result)

        return result

    def _display_result(self, result):
        """Display formatted result"""
        print("\n" + "=" * 60)
        print("🎯 SPAM DETECTION RESULT")
        print("=" * 60)

        # Email preview
        email_preview = result["text"][:80] + (
            "..." if len(result["text"]) > 80 else ""
        )
        print(f"📧 Email: {email_preview}")

        # Result
        if result["is_spam"]:
            print(f"🚨 VERDICT: SPAM")
            print(
                f"🔴 Risk Level: {'HIGH' if result['spam_score'] > 0.7 else 'MEDIUM'}"
            )
        else:
            print(f"✅ VERDICT: LEGITIMATE (HAM)")
            print(
                f"🟢 Safety Level: {'HIGH' if result['confidence'] > 0.8 else 'MEDIUM'}"
            )

        # Metrics
        print(f"📊 Spam Score: {result['spam_score']:.3f}")
        print(f"🎯 Confidence: {result['confidence']:.1%}")

        # Analysis details
        self._show_analysis_details(result["text"])

    def _show_analysis_details(self, text):
        """Show detailed analysis of why email was classified"""
        print(f"\n🔍 Analysis Details:")
        print("-" * 30)

        # Text statistics
        word_count = len(text.split())
        char_count = len(text)
        caps_ratio = sum(1 for c in text if c.isupper()) / len(text) if text else 0

        print(f"📝 Text Length: {char_count} characters, {word_count} words")
        print(f"🔤 Capital Letters: {caps_ratio:.1%}")

        # Keyword analysis
        text_lower = text.lower()

        # Find spam keywords
        found_spam_keywords = [
            kw for kw in self.detector.spam_keywords if kw in text_lower
        ]
        if found_spam_keywords:
            print(f"🚨 Spam Keywords Found: {', '.join(found_spam_keywords[:5])}")

        # Find ham indicators
        found_ham_keywords = [
            kw for kw in self.detector.ham_indicators if kw in text_lower
        ]
        if found_ham_keywords:
            print(f"✅ Legitimate Indicators: {', '.join(found_ham_keywords[:5])}")

        # Pattern analysis
        spam_patterns_found = []
        for pattern in self.detector.spam_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                spam_patterns_found.append("suspicious pattern")

        if spam_patterns_found:
            print(f"⚠️  Suspicious Patterns: {len(spam_patterns_found)} found")

    def test_from_file(self, filename):
        """Test emails from a file"""
        print(f"📁 Testing emails from: {filename}")

        try:
            with open(filename, "r", encoding="utf-8") as f:
                emails = [line.strip() for line in f if line.strip()]

            if not emails:
                print("⚠️  No emails found in file")
                return

            print(f"📧 Found {len(emails)} emails to test")
            print("=" * 60)

            spam_count = 0
            ham_count = 0

            for i, email in enumerate(emails, 1):
                print(f"\n📧 Email {i}/{len(emails)}:")
                print(f"Text: {email[:60]}{'...' if len(email) > 60 else ''}")

                result = self.test_single_email(email, show_details=False)

                if result["is_spam"]:
                    print(f"🚨 SPAM (Score: {result['spam_score']:.2f})")
                    spam_count += 1
                else:
                    print(f"✅ HAM (Score: {result['spam_score']:.2f})")
                    ham_count += 1

            # Summary
            print(f"\n📊 BATCH TEST SUMMARY")
            print("=" * 30)
            print(f"🚨 Spam detected: {spam_count}")
            print(f"✅ Ham detected: {ham_count}")
            print(f"📧 Total emails: {len(emails)}")
            print(f"📈 Spam rate: {spam_count/len(emails):.1%}")

        except FileNotFoundError:
            print(f"❌ File not found: {filename}")
        except Exception as e:
            print(f"❌ Error reading file: {e}")

    def interactive_mode(self):
        """Interactive testing mode"""
        print("\n" + "=" * 70)
        print("🎮 INTERACTIVE EMAIL SPAM TESTER")
        print("=" * 70)
        print("Enter email text to test for spam")
        print("Commands:")
        print("  'quit' or 'exit' - Exit the program")
        print("  'history' - Show test history")
        print("  'stats' - Show session statistics")
        print("  'examples' - Show example emails")
        print("-" * 70)

        while True:
            try:
                user_input = input("\n📧 Enter email text (or command): ").strip()

                if user_input.lower() in ["quit", "exit"]:
                    print("👋 Goodbye!")
                    break

                elif user_input.lower() == "history":
                    self._show_history()
                    continue

                elif user_input.lower() == "stats":
                    self._show_stats()
                    continue

                elif user_input.lower() == "examples":
                    self._show_examples()
                    continue

                elif not user_input:
                    print("⚠️  Please enter some text or a command")
                    continue

                # Test the email
                self.test_single_email(user_input)

            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"❌ Error: {e}")

    def _show_history(self):
        """Show testing history"""
        if not self.test_history:
            print("📝 No emails tested yet")
            return

        print(f"\n📝 TEST HISTORY ({len(self.test_history)} emails)")
        print("-" * 50)

        for i, result in enumerate(self.test_history[-10:], 1):  # Show last 10
            email_preview = result["text"][:40] + (
                "..." if len(result["text"]) > 40 else ""
            )
            status = "🚨 SPAM" if result["is_spam"] else "✅ HAM"
            print(f"{i:2d}. {status} | {email_preview}")

    def _show_stats(self):
        """Show session statistics"""
        if not self.test_history:
            print("📊 No statistics available yet")
            return

        spam_count = sum(1 for r in self.test_history if r["is_spam"])
        ham_count = len(self.test_history) - spam_count
        avg_spam_score = sum(r["spam_score"] for r in self.test_history) / len(
            self.test_history
        )

        print(f"\n📊 SESSION STATISTICS")
        print("-" * 30)
        print(f"📧 Total emails tested: {len(self.test_history)}")
        print(
            f"🚨 Spam detected: {spam_count} ({spam_count/len(self.test_history):.1%})"
        )
        print(f"✅ Ham detected: {ham_count} ({ham_count/len(self.test_history):.1%})")
        print(f"📈 Average spam score: {avg_spam_score:.3f}")

    def _show_examples(self):
        """Show example emails"""
        examples = {
            "Spam Examples": [
                "Congratulations! You won $1000! Call now!",
                "URGENT: Click here to verify your account!",
                "FREE iPhone! Limited time offer!",
                "Amazing deal! 90% off everything!",
            ],
            "Ham Examples": [
                "Hi, don't forget about our meeting tomorrow",
                "Thanks for helping me with the project",
                "The weather is perfect for a picnic",
                "Mom called to check on you",
            ],
        }

        print(f"\n📝 EXAMPLE EMAILS TO TEST")
        print("-" * 40)

        for category, emails in examples.items():
            print(f"\n{category}:")
            for email in emails:
                print(f"  • {email}")


def main():
    """Main function with command line interface"""
    parser = argparse.ArgumentParser(description="Email Spam Tester")
    parser.add_argument("--email", "-e", type=str, help="Single email to test")
    parser.add_argument(
        "--file", "-f", type=str, help="File with emails to test (one per line)"
    )
    parser.add_argument(
        "--interactive", "-i", action="store_true", help="Interactive mode"
    )

    args = parser.parse_args()

    tester = EmailSpamTester()

    print("🚀 Email Spam Tester")
    print(f"📅 Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    try:
        if args.email:
            # Test single email
            print("\n🧪 Testing single email...")
            tester.test_single_email(args.email)

        elif args.file:
            # Test from file
            tester.test_from_file(args.file)

        elif args.interactive:
            # Interactive mode
            tester.interactive_mode()

        else:
            # Default to interactive mode
            print("\nNo specific options provided. Starting interactive mode...")
            tester.interactive_mode()

    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
