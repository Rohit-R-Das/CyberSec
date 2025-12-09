import re

# Common weak passwords list (sample)
weak_passwords = [
    "123456", "password", "12345678", "qwerty", "abc123",
    "111111", "123123", "iloveyou", "admin"
]

def check_password_strength(password):
    score = 0
    remarks = []

    # Length Check
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        remarks.append("❌ Password is too short (min 8 characters).")

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        remarks.append("❌ Add at least 1 uppercase letter.")

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 1
    else:
        remarks.append("❌ Add at least 1 lowercase letter.")

    # Numbers
    if re.search(r"[0-9]", password):
        score += 1
    else:
        remarks.append("❌ Add at least 1 number.")

    # Special Characters
    if re.search(r"[@#$%^&*()_+=\-!]", password):
        score += 1
    else:
        remarks.append("❌ Add at least 1 special character.")

    # Weak password check
    if password.lower() in weak_passwords:
        remarks.append("❌ This is a very common weak password!")

    # Score-based result
    if score >= 6:
        strength = "Strong 💪"
    elif score >= 3:
        strength = "Medium ⚠️"
    else:
        strength = "Weak ❗"

    return strength, remarks


if __name__ == "__main__":
    print("🔐 Password Strength Analyzer 🔍\n")
    user_password = input("Enter your password: ")

    strength, issues = check_password_strength(user_password)

    print("\nPassword Strength:", strength)
    if issues:
        print("\nSuggestions:")
        for msg in issues:
            print("-", msg)
