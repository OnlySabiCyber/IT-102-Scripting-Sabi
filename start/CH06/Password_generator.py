"""
Password Generator
Generates a secure password with minimum of 8 char
"""
#Libraries
import random
import string

#define char pools
UPPERCASE = string.ascii_uppercase
LOWERCASE = string.ascii_lowercase
DIGITS = string.digits
SPECIAL = r"!@#$%^&*()_+-=[]{}|;:',.<>?/"

#minimum pass length
MIN_LENGTH = 8

#Helper function

def get_yes_or_no(prompt: str) -> bool:
    """Ask the user yes or no question"""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y","yes"):
            return True
        if answer in ("n","no"):
            return False
        print("Please enter yes or no: ")
def get_password_length() ->int:
    while True:
        try:
            length = int(input("How long do you want the password?"))
            if length >= MIN_LENGTH:
                return length
            print("Please enter a valid length")
        except ValueError:
            print("Please enter a whole number")

    
    
def get_criteria() -> dict:
    """Take length, uppercase, lowercase, digits, special input from user"""
    length = get_password_length()

    criteria = {
        "length": length,
        "uppercase": get_yes_or_no("Do you want uppercase letters?"),
        "lowercase": get_yes_or_no("Do you want lowercase letters?"),
        "digits": get_yes_or_no("Numbers (0-9)"),
        "special": get_yes_or_no("Do you want special characters?")
    }

#Validator of Criteria
    if not any([criteria["uppercase"], criteria["lowercase"],
           criteria["digits"], criteria["special"]]):
        print("You must select one character type")
        return get_criteria()
    return criteria

def build_pool(criteria: dict) -> tuple[str, list[str]]:
    """This is a character pool"""
    pool = ""
    required = []

    if criteria["uppercase"]:
        pool += UPPERCASE
        required.append(random.choice(UPPERCASE))
    if criteria["lowercase"]:
        pool += LOWERCASE
        required.append(random.choice(LOWERCASE))
    if criteria["digits"]:
        pool += DIGITS
        required.append(random.choice(DIGITS))
    if criteria["special"]:
        pool += SPECIAL
        required.append(random.choice(SPECIAL))
    return pool, required

def generate_password(criteria: dict) -> str:
    """Generation of password"""
    pool, required = build_pool(criteria)
    length = criteria["length"]

    #fill remaining slots with random chars
    remaining_count = length - len(required)
    remaining =  [random.choice(pool) for _ in range (remaining_count)]

    password_chars = required + remaining
    random.shuffle(password_chars)

    return"".join(password_chars)

def main():
    while True:
        criteria = get_criteria()
        password = generate_password(criteria)
        print("This is your password")
        print(f"{password}")

        if not get_yes_or_no("Generate another password (y/n)"):
            print("Stay secure")
            break
        print()

if __name__ == "__main__":
    main()