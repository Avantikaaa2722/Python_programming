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