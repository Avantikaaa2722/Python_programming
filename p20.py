# Write a program to check if a number entered by the user is odd or even.

num=int(input("Enter a number: "))

if(num%2==0):
    print("Number is even")
else:
    print("Number is odd")
    
# Write a program to find the greatest of 3 numbers entered by the user.

a=int(input("Enter first number: "))
b=int(input("Enter Second number: "))
c=int(input("Enter Third number: "))

if(a>=b and a>=c):
    print("a is greater then or equals to b and a is greater equals to c i.e a is largest",a)
elif(b>=a and b>=c):
    print("b is greater then equals to a and b is greater equals to c i.e b is largest",b)
else:
    print("c is the greatest of all",c)
    
#write a program to check if a number is multiple of 7 or not.
x=int(input("Enter a number: "))

if(x %7 ==0):
    print("X is multiple of 7",x)
else:
    print("x is not multiple of 7")
    
