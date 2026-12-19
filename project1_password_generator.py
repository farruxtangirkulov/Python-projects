import random
import string 

password_length = int(input("Enter the length for password: "))

chars = string.ascii_letters
chars += string.digits
chars += string.punctuation

pwd = ""

for char in range(password_length):
    pwd += random.choice(chars)

print(f"Your random password is {pwd}")