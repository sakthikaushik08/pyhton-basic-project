import math
print("====================CALCULATOR=======================")
print(''' your options
                              *add(+)
                              *subract(-)
                              *divide(/)
                              *multiple(*)
                              *sqrt root
                              *percentage(%)

                                       ''')
def calculator(a,b,c):#first calculation start
    if(c=="*"):
        print("multiplication")
        return(a*b)
    elif(c=="/"):
        print("divide")
        return a/b
    elif(c=="+"):
        print("addition")
        return a+b
    elif(c=="-"):
        print("subract")
        return a-b
    elif(c=="sqrt root"):
        print("square root")
        return math.sqrt(a),math.sqrt(b)
    elif(c=="%"):
        print("percentage")
        return(a/100*b)
    else:
        print("invalid input pls check the options!")
        while True:#second program start
            def calculator(a,b,c):
                if(c=="*"):
                    print("multiplication")
                    return(a*b)
                elif(c=="/"):
                    print("divide")
                    return a/b
                elif(c=="+"):
                    print("addition")
                    return a+b
                    
                elif(c=="-"):
                    print("subract")
                    return a-b
                    
                elif(c=="sqrt root"):
                    print("square root")
                    return math.sqrt(a),math.sqrt(b)
                    
                elif(c=="%"):
                    print("percentage")
                    return(a/100*b)
                    
                else:
                    print("invalid input pls check the options!")
            a=int(input("enter the number:"))
            c=input("what you want to do?:")
            b=int(input("enter the number:"))
            print(calculator(a,b,c))#second claculaton end at here
            break

a=int(input("enter the number:"))
c=input("what you want to do?:")
b=int(input("enter the number:"))
print(calculator(a,b,c))#first claculaton end at here
user=input("if youwant to try again (yes/no):")#third program start
if(user=="yes"):
    def calculator(a,b,c):
        if(c=="*"):
            print("multiplication")
            return(a*b)
        elif(c=="/"):
            print("divide")
            return a/b
        elif(c=="+"):
            print("addition")
            return a+b
        elif(c=="-"):
            print("subract")
            return a-b
        elif(c=="sqrt root"):
            print("square root")
            return math.sqrt(a),math.sqrt(b)
        elif(c=="%"):
            print("percentage")
            return(a/100*b)
        else:
            print("invalid input pls check the options!")
            while True:#fourth program start
                def calculator(a,b,c):
                    if(c=="*"):
                        print("multiplication")
                        return(a*b)
                    elif(c=="/"):
                        print("divide")
                        return a/b
                    elif(c=="+"):
                        print("addition")
                        return a+b
                        
                    elif(c=="-"):
                        print("subract")
                        return a-b
                        
                    elif(c=="sqrt root"):
                        print("square root")
                        return math.sqrt(a),math.sqrt(b)
                        
                    elif(c=="%"):
                        print("percentage")
                        return(a/100*b)
                        
                    else:
                        print("invalid input pls check the options!")
                a=int(input("enter the number:"))
                c=input("what you want to do?:")
                b=int(input("enter the number:"))
                print(calculator(a,b,c))#fourt pro end
                break
    a=int(input("enter the number:"))
    c=input("what you want to do?:")
    b=int(input("enter the number:"))
    print(calculator(a,b,c))           
else:
    print("thanks for using ☻☻☻")
