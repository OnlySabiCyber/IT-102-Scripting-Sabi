#!/usr/bin/env python3
# Sample script that writes to a file
# By Sabi Singh

'''
This is a script that asks a series of questions and saves to a file
'''

name = input("What is your name? ")
color = input("What is your favorite color? ")
pet = input("What was your first pet's name? ")
maiden = input("What is your mother's maiden name? ")
school = input("What elementary school did you attend? ")

with open("hackme.txt", "w") as file:
    file.write(f"Name: {name}\n")
    file.write(f"Favorite color: {color}\n")
    file.write(f"First pet: {pet}\n")
    file.write(f"Mothers maiden name: {maiden}\n")
    file.write(f"Elementary: {school}\n")