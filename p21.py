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

#List methods or functions

"""
list=[2,1,3,4,6]

list.append(4) adds one element at end.
list.sorts() sorts in ascending order.
list.sort(reverse=True) sorts in descending order.
In strings also sorting is possible in python.
list.reverse() reverses the list
list.insert(idx,el)insert element at index.
list.remove() removes the occurrences of the elements.
list.pop(idx) removes elements at the index.

"""

list=[2,1,3,4,5]
list.append(6)
list.sort()
list.sort(reverse=True)
list.reverse()
list.insert(1,8)
list.remove(2)
list.pop(4)
print(list)