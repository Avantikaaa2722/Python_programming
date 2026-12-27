#nesting statements
"""
if(cond1):
    if(cond2):
        print()
"""

age=int(input("Enter age: "))

if(age>=18):
    if(age>=80):
        print("Cannot Drive")
    else:
        print("Can Drive")
else:
    print("Cannot Drive")