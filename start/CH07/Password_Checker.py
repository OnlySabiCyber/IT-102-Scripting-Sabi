"""
This script will check if passwords are strong and give a score
"""

#Libraries
import string

password = input("Enter password: ")
#Checks the type of character used
upper_case = any([1 if c in string.ascii_uppercase else 0 for c in password])
lower_case = any([1 if c in string.ascii_lowercase else 0 for c in password])
digits = any([1 if c in string.digits else 0 for c in password])
special = any([1 if c in string.punctuation else 0 for c in password])

characters = [upper_case, lower_case, digits, special]
#small list of common passwords
common_passwords = "123456", "abc123", "password", "abcdef"
if password in common_passwords:
    print("Password is too common try stronger password")
    exit()
score = 0
#Password length scoring
length = len(password)

if length >= 5:
    score += 1
if length >= 8:
    score += 1
if length >= 10:
    score += 1
if length >= 12:
    score += 1
if length >= 14:
    score += 1

#Character type scoring
if sum(characters) >= 2:
    score += 1
if sum(characters) >= 3:
    score += 1
if sum(characters) >= 4:
    score += 1
print(f"Password score: {score}/8")

if score <= 3:
    print("Password is weak")
elif score <= 4:
    print("Password is okay")
else:
    print("Password is strong")