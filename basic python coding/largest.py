# 4.Largest of three numbers
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))
if num1 >= num2:
    if num1 >= num3:
        print("Largest is: ", num1)
    else:
        print("Largest is: ", num3) 
else:
    if num2 >= num3:
        print("Largest is: ", num2)
    else:
        print("Largest is: ", num3)               
   