#!/usr/bin/env python3
"""
Setup Script for Spam Detector
===============================

This script helps set up the spam detector project and ensures everything is working.

Usage:
    python setup.py
    python setup.py --check
    python setup.py --demo

Author: Your Name
Date: September 2025
"""

import os
import sys
import subprocess
import argparse
from datetime import datetime


class SpamDetectorSetup:
    """Setup class for spam detector project"""

    def __init__(self):
        self.project_root = os.path.dirname(os.path.abspath(__file__))
        self.src_dir = os.path.join(self.project_root, "src")
        self.data_dir = os.path.join(self.project_root, "data")
        self.models_dir = os.path.join(self.project_root, "models")

    def print_header(self, title):
        """Print formatted header"""
        print("\n" + "=" * 60)
        print(f"🚀 {title}")
        print("=" * 60)

    def check_python_version(self):
        """Check Python version"""
        print("🐍 Checking Python version...")

        version = sys.version_info
        if version.major < 3 or (version.major == 3 and version.minor < 7):
            print(f"❌ Python {version.major}.{version.minor} is not supported")
            print("   Please use Python 3.7 or higher")
            return False

        print(
            f"✅ Python {version.major}.{version.minor}.{version.micro} is compatible"
        )
        return True

    def check_directories(self):
        """Check and create necessary directories"""
        print("\n📁 Checking directories...")

        directories = [
            ("src", self.src_dir, True),
            ("data", self.data_dir, False),
            ("models", self.models_dir, False),
        ]

        for name, path, required in directories:
            if os.path.exists(path):
                print(f"✅ {name} directory exists")
            elif required:
                print(f"❌ Required {name} directory missing: {path}")
                return False
            else:
                print(f"📁 Creating {name} directory...")
                os.makedirs(path, exist_ok=True)
                print(f"✅ {name} directory created")

        return True

    def check_files(self):
        """Check required files"""
        print("\n📄 Checking files...")

        required_files = [
            "requirements.txt",
            "src/spam_checker.py",
            "src/email_tester.py",
            "src/quick_test.py",
            "notebooks/guides.ipynb",
        ]

        missing_files = []

        for file_path in required_files:
            full_path = os.path.join(self.project_root, file_path)
            if os.path.exists(full_path):
                print(f"✅ {file_path}")
            else:
                print(f"❌ {file_path}")
                missing_files.append(file_path)

        if missing_files:
            print(f"\n⚠️  Missing files: {len(missing_files)}")
            return False

        return True

    def test_imports(self):
        """Test if we can import required modules"""
        print("\n🔧 Testing imports...")

        # Test basic Python imports
        basic_imports = ["os", "sys", "re", "json", "datetime", "argparse"]

        for module in basic_imports:
            try:
                __import__(module)
                print(f"✅ {module}")
            except ImportError:
                print(f"❌ {module}")
                return False

        # Test if we can run our scripts
        print("\n🧪 Testing spam detector scripts...")

        try:
            sys.path.append(self.src_dir)
            from quick_test import QuickSpamDetector

            detector = QuickSpamDetector()
            result = detector.predict("test email")
            print("✅ Quick spam detector works")
        except Exception as e:
            print(f"❌ Error testing spam detector: {e}")
            return False

        return True

    def run_quick_test(self):
        """Run a quick functionality test"""
        print("\n🧪 Running quick functionality test...")

        try:
            sys.path.append(self.src_dir)
            from quick_test import QuickSpamDetector

            detector = QuickSpamDetector()

            # Test spam email
            spam_result = detector.predict("FREE iPhone! Win $1000! Click now!")
            if spam_result["is_spam"]:
                print("✅ Spam detection working")
            else:
                print("⚠️  Spam not detected (may need tuning)")

            # Test ham email
            ham_result = detector.predict("Hi mom, I'll be home for dinner")
            if not ham_result["is_spam"]:
                print("✅ Ham detection working")
            else:
                print("⚠️  Ham classified as spam (may need tuning)")

            print(f"📊 Test completed successfully")
            return True

        except Exception as e:
            print(f"❌ Test failed: {e}")
            return False

    def create_sample_data(self):
        """Create sample data if missing"""
        print("\n📝 Checking sample data...")

        sample_file = os.path.join(self.project_root, "sample_emails.txt")

        if os.path.exists(sample_file):
            print("✅ Sample emails file exists")
            return True

        print("📝 Creating sample emails file...")

        sample_emails = [
            "# Sample emails for testing spam detector",
            "Congratulations! You won $1000! Call now!",
            "Hi John, meeting at 3pm tomorrow in room B",
            "URGENT: Click here to verify your account!",
            "Thanks for dinner last night, it was great!",
            "FREE iPhone offer! Limited time only!",
            "Don't forget mom's birthday next week",
            "Amazing deal! 90% off everything!",
            "The weather is perfect for a picnic",
            "You're a winner! Claim your prize now!",
            "Got your message, I'll call you back",
        ]

        try:
            with open(sample_file, "w", encoding="utf-8") as f:
                for email in sample_emails:
                    f.write(email + "\n")

            print("✅ Sample emails file created")
            return True

        except Exception as e:
            print(f"❌ Error creating sample file: {e}")
            return False

    def show_usage_examples(self):
        """Show usage examples"""
        print("\n📚 USAGE EXAMPLES")
        print("-" * 30)

        examples = [
            ("Simple spam check", 'python src/spam_checker.py "Your email text here"'),
            ("Interactive testing", "python src/email_tester.py --interactive"),
            ("Batch testing", "python src/email_tester.py --file sample_emails.txt"),
            ("Quick demo", "python src/quick_test.py"),
            ("Full demonstration", "python src/demo.py --all"),
            ("Jupyter notebook", "jupyter notebook notebooks/guides.ipynb"),
        ]

        for desc, cmd in examples:
            print(f"🔸 {desc}:")
            print(f"   {cmd}")
            print()

    def run_setup(self):
        """Run complete setup"""
        self.print_header("SPAM DETECTOR SETUP")

        checks = [
            ("Python version", self.check_python_version),
            ("Directories", self.check_directories),
            ("Files", self.check_files),
            ("Imports", self.test_imports),
            ("Sample data", self.create_sample_data),
            ("Functionality", self.run_quick_test),
        ]

        all_passed = True

        for check_name, check_func in checks:
            if not check_func():
                all_passed = False
                break

        print("\n" + "=" * 60)
        if all_passed:
            print("🎉 SETUP COMPLETED SUCCESSFULLY!")
            print("🚀 Spam detector is ready to use!")
            self.show_usage_examples()
        else:
            print("❌ SETUP FAILED")
            print("Please fix the issues above and run setup again.")
        print("=" * 60)

        return all_passed

    def run_check_only(self):
        """Run checks without setup"""
        self.print_header("SPAM DETECTOR STATUS CHECK")

        checks = [
            self.check_python_version(),
            self.check_directories(),
            self.check_files(),
            self.test_imports(),
        ]

        if all(checks):
            print("\n✅ All checks passed! System is ready.")
            return True
        else:
            print("\n❌ Some checks failed. Run full setup to fix issues.")
            return False

    def run_demo(self):
        """Run a quick demo"""
        self.print_header("SPAM DETECTOR DEMO")

        try:
            print("🧪 Testing spam detection with example emails...")

            sys.path.append(self.src_dir)
            from quick_test import QuickSpamDetector

            detector = QuickSpamDetector()

            test_cases = [
                ("Spam: Congratulations! You won $1000! Call now!", True),
                ("Ham: Hi mom, I'll be home for dinner", False),
                ("Spam: URGENT! Click here to verify account!", True),
                ("Ham: Meeting at 3pm in conference room B", False),
            ]

            correct = 0
            total = len(test_cases)

            for text, expected_spam in test_cases:
                result = detector.predict(text)
                is_correct = result["is_spam"] == expected_spam
                status = "✅" if is_correct else "❌"
                verdict = "SPAM" if result["is_spam"] else "HAM"

                print(f"{status} {text[:50]}... → {verdict}")
                if is_correct:
                    correct += 1

            print(
                f"\n📊 Demo Results: {correct}/{total} correct ({correct/total*100:.0f}%)"
            )

            if correct == total:
                print("🎉 Perfect score! Spam detector is working excellently!")
            elif correct >= total * 0.75:
                print("👍 Good performance! Spam detector is working well!")
            else:
                print("⚠️  Performance could be better. Consider tuning parameters.")

            return True

        except Exception as e:
            print(f"❌ Demo failed: {e}")
            return False


def main():
    """Main function"""
    parser = argparse.ArgumentParser(description="Setup spam detector project")
    parser.add_argument(
        "--check", action="store_true", help="Only run checks, no setup"
    )
    parser.add_argument("--demo", action="store_true", help="Run demo after setup")

    args = parser.parse_args()

    setup = SpamDetectorSetup()

    try:
        if args.check:
            success = setup.run_check_only()
        elif args.demo:
            success = setup.run_setup()
            if success:
                setup.run_demo()
        else:
            success = setup.run_setup()

        sys.exit(0 if success else 1)

    except KeyboardInterrupt:
        print("\n👋 Setup cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Setup error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
