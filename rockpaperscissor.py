import random
player=input("enter yoyr choice:")
choice=["rock","paper","scissor"]
computer=random.choice(choice)
if(player=="rock" and computer=="scissor"):
        print("computer:",computer)
        print("player win!♥")
elif(player=='paper' and computer=='rock'):
      print("computer:",computer)
      print("player win!♥")
elif(player=='scissor' and computer=='paper'):
      print("computer:",computer)
      print("player win!♥")
elif(player==computer):
    print("computer:",computer)
    print("game tie")
    while True:
        player=input("enter yoyr choice:")
        choice=("rock","paper","scissor")
        computer=random.choice(choice)
        if(player=="rock" and computer=="scissor"):
                print("computer:",computer)
                print("player win!♥")
                break
        elif(player=='paper' and computer=='rock'):
            print("computer:",computer)
            print("player win!♥")
            break
        elif(player=='scissor' and computer=='paper'):
            print("computer:",computer)
            print("player win!♥")
            break
        elif(player==computer):
            print("computer:",computer)
            print("game tie")
            break
        else:
            print("computer win!☻")
            while True:
                player=input("enter yoyr choice:")
                choice=("rock","paper","scissor")
                computer=random.choice(choice)
                if(player=="rock" and computer=="scissor"):
                        print("computer:",computer)
                        print("player win!♥")
                        break
                elif(player=='paper' and computer=='rock'):
                    print("computer:",computer)
                    print("player win!♥")
                    break
                elif(player=='scissor' and computer=='paper'):
                    print("computer:",computer)
                    print("player win!♥")
                    break
                elif(player==computer):
                    print("computer:",computer)
                    print("game tie")
                    break
                else:
                    print("computer win!")

elif(player!=choice):
    print("invalid input")
    while True:
        player=input("enter yoyr choice:")
        choice=("rock","paper","scissor")
        computer=random.choice(choice)
        if(player=="rock" and computer=="scissor"):
                print("computer:",computer)
                print("player win!♥")
                break
        elif(player=='paper' and computer=='rock'):
            print("computer:",computer)
            print("player win!♥")
            break
        elif(player=='scissor' and computer=='paper'):
            print("computer:",computer)
            print("player win!♥")
            break
        elif(player==computer):
            print("computer:",computer)
            print("game tie")
            while True:
                player=input("enter yoyr choice:")
                choice=("rock","paper","scissor")
                computer=random.choice(choice)
                if(player=="rock" and computer=="scissor"):
                        print("computer:",computer)
                        print("player win!♥")
                        break
                elif(player=='paper' and computer=='rock'):
                    print("computer:",computer)
                    print("player win!♥")
                    break
                elif(player=='scissor' and computer=='paper'):
                    print("computer:",computer)
                    print("player win!♥")
                    break
                elif(player==computer):
                    print("computer:",computer)
                    print("game tie")
                    break
                else:
                    print("computer win!☻")
            
else:
    print("computer win!☻")
    user=input("if you want to play again(yes/no):")
    if user=="yes":
        player=input("enter yoyr choice:")
        choice=("rock","paper","scissor")
        computer=random.choice(choice)
        if(player=="rock" and computer=="scissor"):
                print("computer:",computer)
                print("player win!♥")
        elif(player=='paper' and computer=='rock'):
            print("computer:",computer)
            print("player win!♥")
        elif(player=='scissor' and computer=='paper'):
            print("computer:",computer)
            print("player win!♥")
        elif(player==computer):
            print("computer:",computer)
            print("game tie")
            while True:
                player=input("enter yoyr choice:")
                choice=("rock","paper","scissor")
                computer=random.choice(choice)
                if(player=="rock" and computer=="scissor"):
                        print("computer:",computer)
                        print("player win!♥")
                        break
                elif(player=='paper' and computer=='rock'):
                    print("computer:",computer)
                    print("player win!♥")
                    break
                elif(player=='scissor' and computer=='paper'):
                    print("computer:",computer)
                    print("player win!♥")
                    break
                elif(player==computer):
                    print("computer:",computer)
                    print("game tie")
                    break
                else:
                    print("computer win!☻")
                