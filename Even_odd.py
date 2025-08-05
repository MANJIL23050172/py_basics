# Task:
# get a number from user
# check if it is even or not
# if the number is even, print a statement
# else print a statement
Get = int(input("Enter your Number : "))
even = Get%2
if even==0 :
    print("The number is even")
else:
    print("The number is odd")