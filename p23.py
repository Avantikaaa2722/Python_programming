#Write a program to accept a three favorite movies names from the user and store it in the list.

movies=[]
m1=input("Enter first movie: ")
m2=input("Enter second movie: ")
m3=input("Enter third movie: ")

movies.append(m1)
movies.append(m2)
movies.append(m3)

print(movies)

#Write a program to check if a list is a palindrome of elements.(Hint: Use copy()method).
list1=[1,2,1]
list2=[1,2,3,2,1]

copy_list1=list1.copy()
copy_list1.reverse()

if(copy_list1==list1):
    print("palindrome")
else:
    print("Not palindrome")
    
# Write a program to count the number of students with the 'A' grade in the following tuple.
# ["C","D","A","A","B","B","A"]

grade=("C","D","A","A","B","B","A")
print(grade.count("A"))

# Store the above values in the list & sort them from "A" to "D"
grades=["C","D","A","A","B","B","A"]
grades.sort()
print(grades)