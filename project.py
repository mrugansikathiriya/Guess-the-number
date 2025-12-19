#guess the number

import random     #help  to genertae random number
target=random.randint(1,100)
while True:
    inputuser=input("Guess the target or quit(Q):")
    if(inputuser == "Q"):
        break

    inputuser=int(inputuser)
    if(inputuser == target):
        print("success:correct guess")
        break
    elif(inputuser>target):
        print("Your number is large guess again")
    else:
        print("your number is small guess again")    
print("--------------game over-------------")    