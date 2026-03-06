#Representing prime numbers within a given range

num1=int(input("Enter the first number in the range: "))
num2=int(input("Enter the last number in the range: "))
q=1
if num1<=2:
    print(2)    
for x in range(num1,num2+1):
    for y in range(2,x):
        if(x%y==0):
            break
        elif x//y==1:
            q=2
            print(x)
            break
if q==1:
    print("Not include any numbers in the range")
            
            
