#Grades of Students

Grades=int(input("Grades:"))
if(Grades >= 90):
    print("A")
elif(Grades >= 80 and Grades < 90):
    print("B")
elif(Grades >= 70 and Grades < 80):
    print("C")
else:
    print("D")