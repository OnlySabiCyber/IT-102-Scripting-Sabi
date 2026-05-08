#!/usr/bin/env python3
# Script that "encrypts"/"decrypts" text using base64 encoding
# By Sabi Singh

"""
Take input and encode and decode base 64
"""

#Imported
import base64

#encoding plaintext to base64

def encode_to_base64(plaintext: str) -> str:
    text_as_bytes = plaintext.encode("utf-8")
    encoded_bytes = base64.b64encode(text_as_bytes)
    return encoded_bytes.decode("utf-8")

#base64 back to original

def decode_to_base64(encoded_text: str) -> str:
    encoded_as_bytes = encoded_text.encode("utf-8")
    decoded_bytes = base64.b64decode(encoded_as_bytes)
    return decoded_bytes.decode("utf-8")

# define main

def main():
    print("Base64 encoder/decoder")
    message = input("Enter message to encode: ").strip()
    if not message:
        print("No message entered")
        return
    #encode
    encoded = encode_to_base64(message)
    print(f"Base64: {encoded}")

    #decode
    decoded = decode_to_base64(encoded)
    print(f"Decoded message: {decoded}")

    #validation
    match = decoded == message
    print("Confirmation")
    print()

if __name__ == "__main__":
    main()

    
