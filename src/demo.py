#!/usr/bin/env python3
"""
Spam Detector - Demo Script
===========================

This script provides a comprehensive demonstration of the spam detection system.
It includes example emails and showcases all the functionality.

Usage:
    python demo.py
    python demo.py --interactive
    python demo.py --batch examples.txt

Author: Your Name
Date: September 2025
"""

import sys
import os
import time
import argparse
from datetime import datetime

# Add src directory to path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from simple_detector import SimpleSpamDetector
    from test_models import SpamDetectorTester
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("Make sure you're running this from the correct directory")
    sys.exit(1)


class SpamDetectorDemo:
    """Demo class showcasing spam detection capabilities"""

    def __init__(self):
        self.examples = {
            "spam": [
                "Congratulations! You've won $1000 cash! Call 08712345678 now to claim your prize!",
                "URGENT: Your account will be suspended. Click here to verify immediately!",
                "FREE text alerts! Reply STOP to opt out. Charges may apply.",
                "You have been selected for a special offer! Limited time only!",
                "Click here for amazing discount! 90% off everything!",
                "Win big money now! Text WIN to 12345. Standard rates apply.",
                "Your mobile phone bill is overdue. Pay now or service will be discontinued.",
                "Fantastic deal! Buy one get one free. Act now!",
                "You're a winner! Claim your prize by calling this number.",
                "Hot singles in your area! Click to meet them now!",
            ],
            "ham": [
                "Hi honey, don't forget to pick up milk on your way home. Love you!",
                "Meeting at 3pm in conference room B. Please bring the reports.",
                "Happy birthday! Hope you have a wonderful day!",
                "Thanks for the great dinner last night. Looking forward to seeing you again soon!",
                "Can you help me with the project tomorrow? I'm stuck on the calculations.",
                "The concert was amazing! You should have come with us.",
                "Don't forget about mom's birthday next week. We need to plan something special.",
                "Got your message. I'll call you back after the meeting.",
                "The weather is perfect for a picnic this weekend. Want to join us?",
                "Just arrived at the airport. Flight is delayed by 30 minutes.",
            ],
        }

    def print_header(self, title):
        """Print a formatted header"""
        print("\n" + "=" * 70)
        print(f"🎯 {title.upper()}")
        print("=" * 70)

    def print_section(self, title):
        """Print a formatted section header"""
        print(f"\n📋 {title}")
        print("-" * 50)

    def run_basic_demo(self):
        """Run basic demonstration with simple detector"""
        self.print_header("Basic Spam Detection Demo")

        try:
            # Initialize simple detector
            print("🔧 Initializing Simple Spam Detector...")
            detector = SimpleSpamDetector()
            print("✅ Detector loaded successfully!")

            # Test spam examples
            self.print_section("Testing SPAM Examples")
            correct_spam = 0

            for i, spam_email in enumerate(self.examples["spam"][:5], 1):
                result = detector.predict(spam_email)
                status = "✅ CORRECT" if result["is_spam"] else "❌ MISSED"
                if result["is_spam"]:
                    correct_spam += 1

                print(f"{i}. {spam_email[:50]}{'...' if len(spam_email) > 50 else ''}")
                print(
                    f"   🚨 Prediction: {result['prediction'].upper()} (Confidence: {result['confidence']:.1%}) {status}"
                )
                print()

            # Test ham examples
            self.print_section("Testing HAM (Legitimate) Examples")
            correct_ham = 0

            for i, ham_email in enumerate(self.examples["ham"][:5], 1):
                result = detector.predict(ham_email)
                status = "✅ CORRECT" if not result["is_spam"] else "❌ FALSE POSITIVE"
                if not result["is_spam"]:
                    correct_ham += 1

                print(f"{i}. {ham_email[:50]}{'...' if len(ham_email) > 50 else ''}")
                print(
                    f"   ✅ Prediction: {result['prediction'].upper()} (Confidence: {result['confidence']:.1%}) {status}"
                )
                print()

            # Summary
            total_tests = 10
            total_correct = correct_spam + correct_ham
            accuracy = (total_correct / total_tests) * 100

            self.print_section("Demo Results Summary")
            print(
                f"✅ Correct SPAM detections: {correct_spam}/5 ({correct_spam/5*100:.0f}%)"
            )
            print(
                f"✅ Correct HAM detections: {correct_ham}/5 ({correct_ham/5*100:.0f}%)"
            )
            print(
                f"🎯 Overall accuracy: {total_correct}/{total_tests} ({accuracy:.1f}%)"
            )

        except Exception as e:
            print(f"❌ Error in basic demo: {e}")
            return False

        return True

    def run_advanced_demo(self):
        """Run advanced demonstration with all models"""
        self.print_header("Advanced Multi-Model Comparison")

        try:
            # Initialize advanced tester
            print("🔧 Initializing Advanced Tester...")
            tester = SpamDetectorTester()
            print("✅ All models loaded successfully!")

            # Test a few examples with all models
            test_cases = [
                ("Congratulations! You won £1000! Call now!", "Expected: SPAM"),
                ("Hi mom, I'll be home for dinner tonight", "Expected: HAM"),
                ("URGENT: Click here to verify your account", "Expected: SPAM"),
            ]

            self.print_section("Multi-Model Predictions")

            for i, (email, expected) in enumerate(test_cases, 1):
                print(f"\n{i}. Email: '{email}'")
                print(f"   {expected}")
                print("   " + "-" * 40)

                result = tester.predict_email(email)
                consensus = result["consensus"]

                print(
                    f"   🎯 Consensus: {consensus['prediction'].upper()} ({consensus['confidence']:.1%})"
                )
                print(f"   📊 Agreement: {consensus['agreement']}")

                # Show individual model predictions
                for model_key, pred in result["predictions"].items():
                    emoji = "🚨" if pred["is_spam"] else "✅"
                    print(
                        f"   {emoji} {pred['model_name']}: {pred['prediction'].upper()} ({pred['confidence']:.1%})"
                    )

        except Exception as e:
            print(f"❌ Error in advanced demo: {e}")
            return False

        return True

    def run_performance_demo(self):
        """Demonstrate performance characteristics"""
        self.print_header("Performance Demonstration")

        try:
            detector = SimpleSpamDetector()

            # Test processing speed
            self.print_section("Speed Test")
            test_email = (
                "This is a test email to measure processing speed and performance."
            )

            # Warm-up
            detector.predict(test_email)

            # Measure time for 100 predictions
            start_time = time.time()
            for _ in range(100):
                detector.predict(test_email)
            end_time = time.time()

            avg_time = (end_time - start_time) / 100
            emails_per_second = 1 / avg_time

            print(f"⏱️  Average prediction time: {avg_time*1000:.2f} ms")
            print(f"🚀 Emails per second: {emails_per_second:.0f}")

            # Test batch processing
            self.print_section("Batch Processing Test")
            batch_emails = self.examples["spam"][:3] + self.examples["ham"][:3]

            start_time = time.time()
            batch_results = detector.predict_batch(batch_emails)
            end_time = time.time()

            batch_time = end_time - start_time
            print(
                f"⏱️  Batch processing time: {batch_time:.3f} seconds for {len(batch_emails)} emails"
            )
            print(f"🚀 Batch rate: {len(batch_emails)/batch_time:.1f} emails/second")

            # Show batch results summary
            spam_detected = sum(1 for r in batch_results if r["is_spam"])
            print(
                f"📊 Batch results: {spam_detected} spam, {len(batch_emails)-spam_detected} ham detected"
            )

        except Exception as e:
            print(f"❌ Error in performance demo: {e}")
            return False

        return True

    def run_interactive_demo(self):
        """Run interactive demonstration"""
        self.print_header("Interactive Demo Mode")

        try:
            detector = SimpleSpamDetector()

            print("🎮 Interactive Spam Detector")
            print("Enter email text to test, or 'quit' to exit")
            print("Type 'examples' to see sample emails")
            print("-" * 50)

            while True:
                try:
                    user_input = input("\n📧 Enter email: ").strip()

                    if user_input.lower() == "quit":
                        print("👋 Goodbye!")
                        break

                    elif user_input.lower() == "examples":
                        print("\n📝 Example emails to try:")
                        print("SPAM examples:")
                        for spam in self.examples["spam"][:3]:
                            print(f"   • {spam}")
                        print("\nHAM examples:")
                        for ham in self.examples["ham"][:3]:
                            print(f"   • {ham}")
                        continue

                    elif not user_input:
                        print("⚠️  Please enter some text")
                        continue

                    # Make prediction
                    result = detector.predict(user_input)
                    status_emoji = "🚨" if result["is_spam"] else "✅"

                    print(f"\n{status_emoji} Result: {result['prediction'].upper()}")
                    print(f"🎯 Confidence: {result['confidence']:.1%}")
                    print(f"📊 Spam probability: {result['probability_spam']:.1%}")

                except KeyboardInterrupt:
                    print("\n👋 Goodbye!")
                    break
                except Exception as e:
                    print(f"❌ Error: {e}")

        except Exception as e:
            print(f"❌ Error in interactive demo: {e}")
            return False

        return True

    def create_sample_file(self, filename="sample_emails.txt"):
        """Create a sample file for batch testing"""
        sample_emails = self.examples["spam"][:3] + self.examples["ham"][:3]

        with open(filename, "w", encoding="utf-8") as f:
            for email in sample_emails:
                f.write(email + "\n")

        print(f"📁 Sample file created: {filename}")
        return filename

    def run_batch_demo(self, filename=None):
        """Run batch processing demonstration"""
        self.print_header("Batch Processing Demo")

        try:
            tester = SpamDetectorTester()

            # Create sample file if none provided
            if filename is None:
                filename = self.create_sample_file()

            # Run batch test
            print(f"📁 Processing batch file: {filename}")
            results = tester.batch_test_from_file(filename, "batch_results.csv")

            if results:
                # Show sample results
                self.print_section("Sample Results")
                for i, result in enumerate(results[:3], 1):
                    consensus = result["consensus"]
                    email_preview = result["email_text"][:50] + (
                        "..." if len(result["email_text"]) > 50 else ""
                    )
                    status = "🚨" if consensus["is_spam"] else "✅"

                    print(f"{i}. {email_preview}")
                    print(
                        f"   {status} {consensus['prediction'].upper()} ({consensus['confidence']:.1%})"
                    )

                print(f"\n💾 Full results saved to: batch_results.csv")

        except Exception as e:
            print(f"❌ Error in batch demo: {e}")
            return False

        return True

    def run_full_demo(self):
        """Run complete demonstration"""
        print("🚀 Welcome to the Spam Detector Complete Demonstration!")
        print("=" * 70)
        print(f"📅 Demo started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

        demos = [
            ("Basic Detection", self.run_basic_demo),
            ("Advanced Multi-Model", self.run_advanced_demo),
            ("Performance Testing", self.run_performance_demo),
        ]

        success_count = 0

        for name, demo_func in demos:
            print(f"\n🔄 Running {name} demo...")
            try:
                if demo_func():
                    print(f"✅ {name} demo completed successfully")
                    success_count += 1
                else:
                    print(f"❌ {name} demo failed")
            except Exception as e:
                print(f"❌ {name} demo error: {e}")

        # Final summary
        self.print_header("Demo Summary")
        print(f"✅ Successful demos: {success_count}/{len(demos)}")
        print(f"📅 Demo completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

        if success_count == len(demos):
            print("🎉 All demonstrations completed successfully!")
            print("🚀 Your spam detection system is ready for production!")
        else:
            print("⚠️  Some demonstrations failed. Check the error messages above.")

        return success_count == len(demos)


def main():
    """Main function with command line interface"""
    parser = argparse.ArgumentParser(description="Spam Detector Demonstration")
    parser.add_argument("--basic", action="store_true", help="Run basic demo only")
    parser.add_argument(
        "--advanced", action="store_true", help="Run advanced demo only"
    )
    parser.add_argument(
        "--performance", action="store_true", help="Run performance demo only"
    )
    parser.add_argument(
        "--interactive", "-i", action="store_true", help="Run interactive demo"
    )
    parser.add_argument("--batch", "-b", type=str, help="Run batch demo with file")
    parser.add_argument("--all", action="store_true", help="Run all demos")

    args = parser.parse_args()

    demo = SpamDetectorDemo()

    try:
        if args.basic:
            demo.run_basic_demo()
        elif args.advanced:
            demo.run_advanced_demo()
        elif args.performance:
            demo.run_performance_demo()
        elif args.interactive:
            demo.run_interactive_demo()
        elif args.batch:
            demo.run_batch_demo(args.batch)
        elif args.all:
            demo.run_full_demo()
        else:
            # Default behavior - run basic demo
            print("🎯 Running basic demonstration (use --help for more options)")
            demo.run_basic_demo()

            # Ask if user wants to try interactive mode
            try:
                choice = (
                    input("\n🎮 Would you like to try interactive mode? (y/n): ")
                    .strip()
                    .lower()
                )
                if choice in ["y", "yes"]:
                    demo.run_interactive_demo()
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")

    except Exception as e:
        print(f"❌ Demo error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
