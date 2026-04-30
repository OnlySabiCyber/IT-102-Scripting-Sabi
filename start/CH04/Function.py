'''
Conditional and loop that takes input from the user 
and if user types "y" reply is "Yeah it is" Repeated 10 times
'''

answer = input("Is today a good day? y/n ").lower()
#Function added
def send_message():
    for x in range(10):
        print("Yeah it is")

if answer == "y":
    send_message()
#Set up for answer n
elif answer == "n":
    print("I hope it gets better!")
#Invalid answer
else:
    print("please pick y or n")