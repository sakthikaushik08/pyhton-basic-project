print('''note1: when you wicket by computer the game end!
note2: your score will be displayed when you got out
        📒 your option to enter:➡️ (1,2,3,4,6)
''')
import random
run=0
while True:
    choice=[1,2,3,4,6]
    user=int(input("entre your run🏏:"))
    computer=random.choice(choice)
    if user!=1  and user!=2 and user!=3 and user!=4 and user!=6:
        print("invalid input!❌")
        while True:#second chance
            choice=[1,2,3,4,6,]
            user=int(input("entre your run🏏:"))
            computer=random.choice(choice)
            if user!=1  and user!=2 and user!=3 and user!=4 and user!=6:
                print("invalid input!❌",)
                print("restart the game")
                break;
            elif user!=computer:
                run=run+user
                if run==50:
                    print("batter fifty⚡🔥")
            elif user==computer:
                print("wicket❕")
                if run==0:
                    print("duck out🦆😂")
                    break;
                print(f"batter score: {run}👌")
                print(f"target🎯 {run+1}")
                break;
            break;
        break;
    elif user!=computer:#first program
        run=run+user
        if run==50:
            print("batter fifty⚡🔥")
    elif user==computer:
        print("wicket❕")
        if run==0:
            print("duck out🦆😂")
            break;
        print(f"batter score: {run}👌")
        print(f"target🎯 {run+1}")
        break;

