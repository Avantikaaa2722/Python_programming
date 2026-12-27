#Indexing

"""Indexing means positioning .Index helps us to access characters.
We can't manipulate or modify characters.
"""

str="Hello World"
print(str[0])


""" Slicing
Accessing the parts of the string

Syntax:str[starting_idx:ending_idx]"""

str1=("Hello World")
print(str1[6:10])
print(str1[6:])# to go till last index.another way for it[6:len(str)].

#Negative indexing
#Backward counting is possible.

strs="apple"

print(strs[-5:-2])

"""String Functions
str="I'm a coder"
str.endswith("er") #returns true if string ends with substr."""

str1="I'm Studying python from Apna college."
print(str1.endswith("ege"))


#str.capitalize() used to capitalize the first character in the string

str2="i love coding"
print(str2.capitalize())

#str.replace("old","new") replace the occurrences of old value to new value.
str3="i love coding"
print(str3.replace("o","a"))

#Str.find(word) to search from the word in the string if it exists its starting index is returned to it.

str4="i love coding"
print(str4.find("love"))

#str.count("am") count function counts the occurences in the string of a substring.

str5="I'm from modern college from pune"
print(str5.count("from"))