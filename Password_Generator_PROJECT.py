import random

# Define character sets
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
           'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
           'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
           'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+', '@', '?']

# Welcome message
print("🔐 Welcome to the PyPassword Generator 🔐")
print("----------------------------------------")

# User input
no_letters = int(input("How many letters would you like in your password? 🅰️  "))
no_symbols = int(input("How many symbols would you like? 💎  "))
no_numbers = int(input("How many numbers would you like? 🔢  "))

# ---------------- Easy Level ----------------
password = ""

for _ in range(no_letters):
    password += random.choice(letters)

for _ in range(no_symbols):
    password += random.choice(symbols)

for _ in range(no_numbers):
    password += random.choice(numbers)

print("\n✨ Easy Password Generated: ", password)

# ---------------- Hard Level ----------------
password_list = []

for _ in range(no_letters):
    password_list.append(random.choice(letters))

for _ in range(no_symbols):
    password_list.append(random.choice(symbols))

for _ in range(no_numbers):
    password_list.append(random.choice(numbers))

random.shuffle(password_list)

hard_password = "".join(password_list)
print("💪 Strong Password Generated: ", hard_password)
print("----------------------------------------")
print("✅ Copy and use it securely!")
