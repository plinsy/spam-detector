#!/usr/bin/env python3
"""
Spam Checker - Simple Command Line Tool
=======================================

A simple, one-command spam checking tool for quick email testing.

Usage Examples:
    python spam_checker.py "Your email text here"
    python spam_checker.py --quiet "Email text"
    python spam_checker.py --score "Email text"

Author: Your Name
Date: September 2025
"""

import sys
import argparse
from quick_test import QuickSpamDetector


def check_spam(text, quiet=False, show_score=False):
    """
    Check if text is spam

    Args:
        text (str): Email text to check
        quiet (bool): Only output result, no details
        show_score (bool): Show spam score

    Returns:
        bool: True if spam, False if ham
    """
    detector = QuickSpamDetector()
    result = detector.predict(text)

    if quiet:
        # Just output SPAM or HAM
        print("SPAM" if result["is_spam"] else "HAM")
    elif show_score:
        # Output with score
        status = "SPAM" if result["is_spam"] else "HAM"
        print(f"{status} (Score: {result['spam_score']:.3f})")
    else:
        # Full output
        emoji = "🚨" if result["is_spam"] else "✅"
        status = "SPAM" if result["is_spam"] else "HAM"
        confidence = result["confidence"]

        print(f"{emoji} {status} (Confidence: {confidence:.1%})")

        if result["is_spam"]:
            risk = "HIGH" if result["spam_score"] > 0.7 else "MEDIUM"
            print(f"Risk Level: {risk}")

        # Show first few keywords found
        text_lower = text.lower()
        spam_keywords_found = [
            kw for kw in detector.spam_keywords[:10] if kw in text_lower
        ]
        if spam_keywords_found and len(spam_keywords_found) > 0:
            print(f"Keywords: {', '.join(spam_keywords_found[:3])}")

    return result["is_spam"]


def main():
    """Main function"""
    parser = argparse.ArgumentParser(
        description="Simple spam checker for email text",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python spam_checker.py "Congratulations! You won $1000!"
  python spam_checker.py --quiet "Meeting tomorrow at 3pm"
  python spam_checker.py --score "FREE iPhone offer!"
        """,
    )

    parser.add_argument("text", help="Email text to check")
    parser.add_argument(
        "--quiet", "-q", action="store_true", help="Only output SPAM or HAM"
    )
    parser.add_argument("--score", "-s", action="store_true", help="Show spam score")

    # If no arguments provided, show help
    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(1)

    args = parser.parse_args()

    try:
        is_spam = check_spam(args.text, args.quiet, args.score)

        # Exit with code 1 if spam (useful for scripts)
        sys.exit(1 if is_spam else 0)

    except Exception as e:
        if not args.quiet:
            print(f"Error: {e}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
