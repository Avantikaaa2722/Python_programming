#Expression execution

A,B=2,3
C=4

print(A+B*C)

#Integer division with float will give int answer but will display as float value

X,Y=1.5,3
Z=X//Y

print(Z,X/Y)

#Result of two division operators will be int
x,y=1,2
z=x/y
print(z)

#Floor gives closest integer which is lesser then or equals to float value.
#Note: Result of A//B is same as A/B
#eg
a,b=-12,5
c=a//b

print(c)

#Remainder is negative when denominator is -ve
#eg
s,w=2,-5
j=s%w

print(j)

g,h=-2,5
i=g%h

print(i)

#Input in python

name=(input("Name: "))
print(name)

Age=int(input("Age: "))
print(Age)

price=float(input("Enter price: "))
print(price)

#Practice Time

# /* is used to give in python for single line comment=>False
#2NDName is an invalid identifier in python=>True.
#** is a valid arithmetic operator in python=>True.
#in is a logical operator in python=>False.
#Variable declaration is implicit in python=>True.

#Consider the given expression : Not True and False or True
#Which of the following is not correct output of the given expression is evaluated.
# ANS: True.
