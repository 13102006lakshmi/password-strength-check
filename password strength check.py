def check_password(password):
    score = 0

    if len(password) >= 8:
        score += 1

    if any(c.isupper() for c in password):
        score += 1

    if any(c.islower() for c in password):
        score += 1

    if any(c.isdigit() for c in password):
        score += 1

    if any(c in "!@#$%^&*" for c in password):
        score += 1

    if score == 5:
        print("Very Strong Password")
    elif score >= 3:
        print("Strong Password")
    elif score == 2:
        print("Medium Password")
    else:
        print("Weak Password")

password = input("Enter your password: ")
check_password(password)