num=int(input("enter the number:"))
count=0
for x in str(num):
    count+=1
print(count)
result=0
for y in str(num):
    y=int(y)
    pow=y**count
    result=pow+result
print(result)
if(result==num):
    print("amstrong number")
else:
    print("non amstrong number")