import random
import string

def generate_password(length=12):
    if length < 6:
        raise ValueError("Password length should be at least 6 characters for better security.")
    
    upper = string.ascii_uppercase
    lower = string.ascii_lowercase
    digits = string.digits

    password = [
        random.choice(upper),
        random.choice(lower),
        random.choice(digits)
    ]

    all_chars = upper + lower + digits
    password += random.choices(all_chars, k=length - 3)

    random.shuffle(password)

    return ''.join(password)

if __name__ == "__main__":
    print("Generated password:", generate_password(12))
