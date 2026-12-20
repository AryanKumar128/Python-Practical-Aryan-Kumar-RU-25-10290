# Name: Aryan Kumar
# Roll Number: RU-25-10290
# Unit: 1
# Question Number: 1.2
# Text Forensics & Password Policy Auditor

import re
from collections import Counter

def password_audit(password):
    rules = {
        "At least 10 characters": len(password) >= 10,
        "Contains uppercase and lowercase": any(c.isupper() for c in password) and any(c.islower() for c in password),
        "Contains a digit": any(c.isdigit() for c in password),
        "Contains a special symbol": any(not c.isalnum() and not c.isspace() for c in password),
        "Contains no spaces": not any(c.isspace() for c in password),
    }
    score = sum(rules.values())
    for rule, passed in rules.items():
        print(f"{'PASS' if passed else 'FAIL'} - {rule}")
    print(f"Password strength: {score}/5")
    return score

def mask_preview(text):
    # Mask email addresses and phone-like digit sequences without exposing them.
    text = re.sub(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}',
                  lambda m: m.group(0)[:2] + "***@" + m.group(0).split("@")[-1], text)
    text = re.sub(r'\b\d{10}\b',
                  lambda m: m.group(0)[:2] + "******" + m.group(0)[-2:], text)
    return text

def main():
    paragraph = input("Enter a multi-word paragraph: ").strip()
    password = input("Enter a candidate password: ")

    words = re.findall(r"\b[\w']+\b", paragraph)
    sentences = [s for s in re.split(r'[.!?]+', paragraph) if s.strip()]
    counts = Counter()
    for char in paragraph:
        if char.isupper(): counts["Uppercase"] += 1
        elif char.islower(): counts["Lowercase"] += 1
        elif char.isdigit(): counts["Digits"] += 1
        elif char.isspace(): counts["Spaces"] += 1
        else: counts["Special symbols"] += 1

    print("\n--- TEXT FORENSICS REPORT ---")
    print("Word count:", len(words))
    print("Sentence count:", len(sentences))
    print("Character count:", len(paragraph))
    for key in ("Uppercase", "Lowercase", "Digits", "Special symbols", "Spaces"):
        print(f"{key}: {counts[key]}")

    palindrome_words = [w for w in words if len(w) > 1 and w.lower() == w[::-1].lower()]
    print("Palindrome words:", palindrome_words or "None")
    print("Reversed words:", [w[::-1] for w in words])
    print("Masked preview:", mask_preview(paragraph))

    print("\n--- PASSWORD POLICY AUDIT ---")
    password_audit(password)

if __name__ == "__main__":
    main()
