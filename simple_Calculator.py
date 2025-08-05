Num1 = float(input("Enter 1st number :"))
Num2 = float(input("Enter 2st number :"))
op = input("Enter operator (+, -, *, /,**) :")

if op == "+":
    print("Your Answer is ",Num1+Num2)
elif op == "-":
    print("Your Answer is ",Num1-Num2)
elif op == "*":
    print("Your Answer is ",Num1*Num2)
elif op == "/":
    print("Your Answer is ",Num1/Num2)
elif op == "**":
    print("Your Answer is ",Num1**Num2)
else:
    print("Invalid operator")