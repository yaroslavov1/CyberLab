
import re
import getpass
import string


def analyze_password(password):
    score = 0
    feedback = []

    # Length check
    if len(password) >= 16:
        score += 2
    elif len(password) >= 12:
        score += 1
    else:
        feedback.append("Use at least 12 characters.")

    # Character diversity
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters.")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add numbers.")

    if re.search(rf"[{re.escape(string.punctuation)}]", password):
        score += 1
    else:
        feedback.append("Add special characters.")

    # Common weak passwords
    common_passwords = {
        "password",
        "123456",
        "123456789",
        "qwerty",
        "admin",
        "password123"
    }

    if password.lower() in common_passwords:
        score = 0
        feedback.append("This is a commonly used weak password!")

    # Repeated characters
    if re.search(r"(.)\1{3,}", password):
        score -= 2
        feedback.append("Avoid repeated characters.")

    # Final rating
    if score >= 6:
        rating = "STRONG"
    elif score >= 4:
        rating = "MEDIUM"
    else:
        rating = "WEAK"

    return rating, score, feedback


print("=" * 40)
print("   CYBERLAB PASSWORD SECURITY ANALYZER")
print("=" * 40)

password = getpass.getpass("Enter password (hidden): ")

rating, score, feedback = analyze_password(password)

print("\n=== ANALYSIS RESULTS ===")
print("Rating:", rating)
print("Score:", score, "/ 6")

if feedback:
    print("\nRecommendations:")
    for item in feedback:
        print("-", item)
else:
    print("Excellent! No basic improvements suggested.")

print("\nAnalysis completed.")
