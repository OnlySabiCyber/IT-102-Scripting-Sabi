#!/usr/bin/env python3
# Script that encrypts/decrypts text using ROT13
# By Sabi Singh

def caesar_encrypt(message: str, shift: int) -> str:
    """
    encrypting by shifting each letter a shift amount
    """

    result = []
    for char in message:
        if char .isupper():
            shifted = (ord(char) - ord("A") + shift) % 26 + ord("A")
            result.append(chr(shifted))
        elif char.islower():
            shifted = (ord(char) - ord("a") + shift) % 26 + ord("a")
            result.append(chr(shifted))
        else:
            result.append(char)
    return "".join(result)

def caesar_decrypt(ciphertext: str, shift: int) -> str:
    """
    decrypt caesar cipher 
    """
    return caesar_encrypt(ciphertext, -shift)

def get_shift_value() -> int:
    """
    prompt for amount of shifts
    """
    while True:
        try:
            shift = int(input("Enter a value between 1-25: "))
            if 1 <= shift <= 25:
                return shift
            print("Please enter a valid shift")
        except ValueError:
            print("That is not a valid number or integer")


def main():
    print("Caesar Cipher encrypt/decrypt")
    message = input("Enter a message: ").strip()
    if not message:
        print("No message entered")
        return
    
    #get shift value
    shift = get_shift_value()

    #encrypt
    encrypted = caesar_encrypt(message, shift)
    print(f"Encrypted message: {encrypted}")

    #decrypt if user pleases
    answer = input("Decrypt message? (Yes/No): ").strip().lower()
    if answer in ("yes", "y"):
        decrypted = caesar_decrypt(encrypted, shift)
        print(f"Decrypted message: {decrypted}")

        #confirm
        match = decrypted == message
        print("Valid match")
    else:
        print("Decryption skipped")
    print()

if __name__ == "__main__":
    main()