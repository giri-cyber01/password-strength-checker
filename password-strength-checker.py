import re

def check_password_strength(password: str) -> tuple[str, list[str]]:
    score = 0
    feedback = []

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters (12+ recommended).")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add at least one number.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add at least one special character.")

    if score >= 6:
        rating = "Strong"
    elif score >= 4:
        rating = "Moderate"
    else:
        rating = "Weak"

    return rating, feedback

def main():
    print("--- Password Strength Checker ---")
    user_pwd = input("Enter a password to evaluate: ")
    rating, tips = check_password_strength(user_pwd)

    print(f"\n[+] Strength Rating: {rating}")
    if tips:
        print("[!] Suggestions to improve:")
        for tip in tips:
            print(f"    - {tip}")

if __name__ == "__main__":
    main()