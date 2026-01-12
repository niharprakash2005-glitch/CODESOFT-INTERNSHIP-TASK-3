import random

letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers = "0123456789"
symbols = "!@#$%^&*"

length = int(input("Password length: "))
all_chars = letters + numbers + symbols

password = ""
for i in range(length):
    password += random.choice(all_chars)

print("Your Password:", password)