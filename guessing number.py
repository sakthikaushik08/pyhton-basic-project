import random
print("**************GUESSING NUMBER*****************")
print("guess the number from 1 to 10")
try:
    player=int(input("enter the number:"))
    computer=random.randint(1,10)
except Exception:
    print("invalid input!!")
if(player==computer):
    print("you win!")
elif(player<computer):
    print("too low")
    while True:
         player=int(input("enter the number:"))
         if(player==computer):
                print("you win!")
                break
         elif(player<computer):
                print("too low")
         elif(player>computer):
                print("too high")
         else:
                print("nope")
elif(player>computer):
    print("too high")
    while True:
        player=int(input("enter the number:"))
        if(player==computer):
                print("you win!")
                break
        elif(player<computer):
                print("too low")
        elif(player>computer):
                print("too high")
        else:
                print("nope")
else:
    print("nope")
