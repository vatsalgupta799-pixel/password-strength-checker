import re

def check_password_strength(password):
    strength = 0
    remarks = ""

    # Criteria
    if len(password) >= 8:
        strength += 1
    if re.search(r"[A-Z]", password):
        strength += 1
    if re.search(r"[a-z]", password):
        strength += 1
    if re.search(r"[0-9]", password):
        strength += 1
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1

    # Rating
    if strength <= 2:
        remarks = "Weak"
    elif strength == 3:
        remarks = "Moderate"
    elif strength == 4:
        remarks = "Strong"
    else:
        remarks = "Very Strong"

    return strength, remarks


password = input("Enter your password: ")
score, result = check_password_strength(password)

print("\nPassword Strength Score:", score, "/ 5")
print("Password Strength:", result)
