import random
import string

def generate_password(length=16):
    chars = string.ascii_letters + string.digits + "!@#$%^&*()"
    return "".join(random.choice(chars) for _ in range(length))

if __name__ == "__main__":
    print("Password Generator")
    print("-" * 30)
    for i in range(5):
        print(f"Option {i+1}: {generate_password()}")
