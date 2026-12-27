#Tuples in Python
"""
It is a built in datatype it is immutable whose value can't be changed.It is in parenthesis/ round braces.
"""
tup=(2,1,4,5,3,4)
print(type(tup))
print(tup[0])
print(tup[1:3])

#every single element in tuple is created with a comma separated always.
a=(1,)
print(a)

"""
Tuple Methods
tup=(2,1,3,1,4)
tup.index(el) returns index of first occurence.
tup.count(el) counts total occurence.
"""

tupl=(2,1,3,4,5,2,2,4)
print(tupl.index(3))
print(tupl.count(2))