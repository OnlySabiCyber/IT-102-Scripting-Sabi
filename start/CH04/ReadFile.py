#!/usr/bin/env python3
# Sample script that reads from a file
# By Sabi Singh

'''
This is a script that reads hackme.txt
'''

with open("hackme.txt", "r") as file:
    content = file.read()
print("Here is someone to hack - information")
print(content)