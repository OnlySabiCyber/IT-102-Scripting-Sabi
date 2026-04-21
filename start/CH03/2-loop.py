'''
Conditional and loop that takes input from the user 
and if user types "y" reply is "Yes it is" Repeated 10 times
'''

answer = input("Is today a good day? y/n ").lower()
if answer == "y":
    for x in range(10):
        print("Yes it is")
#Set up for answer n
elif answer == "n":
    print("I hope it gets better!")
#Invalid answer
else:
    print("please pick y or n")