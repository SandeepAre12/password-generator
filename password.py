import random
import string

print("=== Password Generator ===")

length = int(input("Enter password length: "))

letters = string.ascii_letters
digits = string.digits
symbols = string.punctuation

# ensure strong password
password = [
    random.choice(letters),
    random.choice(digits),
    random.choice(symbols)
]

all_chars = letters + digits + symbols

for i in range(length - 3):
    password.append(random.choice(all_chars))

random.shuffle(password)

final_password = ''.join(password)

print("Generated Password:", final_password)