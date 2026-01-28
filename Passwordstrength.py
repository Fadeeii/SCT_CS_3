import re

def check_password_strength(password):
    # Criteria flags
    length_criteria = len(password) >= 8
    upper_criteria = re.search(r'[A-Z]', password) is not None
    lower_criteria = re.search(r'[a-z]', password) is not None
    number_criteria = re.search(r'[0-9]', password) is not None
    special_criteria = re.search(r'[!@#$%^&*(),.?":{}|<>]', password) is not None

    # Calculate score
    criteria = [length_criteria, upper_criteria, lower_criteria, number_criteria, special_criteria]
    score = sum(criteria)

    # Feedback logic
    if score == 5:
        return "Strong (5/5) 💪"
    elif score >= 3:
        return "Medium (3/4) ⚠️"
    else:
        return "Weak (Below 3) ❌"

# --- Testing the tool ---
user_input = input("Enter a password to test: ")
strength = check_password_strength(user_input)
print(f"Strength Assessment: {strength}")
