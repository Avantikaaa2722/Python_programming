#Single line conditional if or Ternary operator.
#Value 
#Syntax: <var>=<val1>if<condition>else<val2>
food=input("food: ")
eat="Yes"if food=="Cake"else "no"

print(eat)

#In Statement form
#Syntax: <st1> if<condition>else<st2>
food=input("food: ")
print("sweet")if food=="cake"or food=="jalebi" else print("Not Sweet")

#Clever if or Ternary operator
#Syntax: <var>=(false_val,true_val)[<condition>]

age=int(input("age: "))
vote=("Yes","No")[age>=18]

#eg2:
sal=float(input("Salary: "))
tax=sal*(0.1,0.2)[sal<=50000]
print(tax)