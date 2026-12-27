""" List & tuples in Python:
It is a built in datatype written in square braces and separated by commas.
It can store elements of different data type like int,float,double,string etc.
String are immutable(not changeable) in python & Lists are mutable(changeble).
"""

marks=[94.5,78,89.3,67.9,88.3,"Karan",10]
print(marks)
print(len(marks))
print(type(marks))
print(marks[5])
marks[5]="amit"
print(marks)
print(marks[0])
print(marks[1])

"""List Slicing:
Similar to string slicing.
Syntax  : list_name=[starting_idx:ending_idx]
"""

student=["amit","anup","shekhar","prajwal","parth"]

print(student)
print(student[0:3])
print(student[1:])

#Negative index
print(student[-3:-1])