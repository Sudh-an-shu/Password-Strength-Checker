import re

def check_password(password):
    score = 0
    feedback = []

    # Check password length
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters.")

    # Check uppercase letter
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add an uppercase letter.")

    # Check lowercase letter
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add a lowercase letter.")

    # Check digit
    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add a number.")

    # Check special character
    if re.search(r"[^a-zA-Z0-9]", password):
        score += 1
    else:
        feedback.append("Add a special character.")

    # Decide password strength
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, feedback