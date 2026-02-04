import random as rand
num=rand.randint(1,100)
name=input("Hi, enter your name:")
print("Welcome",name,"i have thought of a number between 1-100, you have to guess","\n")
print("You only have 6 guesses","\n")
if num%2==0:
    print("The number is even","\n")
else:
    print("The number is odd","\n")
print("Go Ahead Guess!","\n")
i=1
while i<7:
    guess=int(input("Guess:"))
    if guess>num:
        print("The guess you have entered is too high","\n","Try again!")
    elif guess<num:
        print("The guess you have entered is too low","\n","Try again!")
    elif guess==num:
        print("Yay you guessed it correctly")
        break
    if i==1:
        print("Only 5 guesses left")
    elif i==2:
        print("Only 4 guesses left")
    elif i==3:
        print("Only 3 guesses left") 
    elif i==4:
        print("Only 2 guesses left") 
    elif i==5:
        print("Only 1 guess left") 
    else:
        print("No guesses left")
    i+=1