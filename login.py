# Task(Login)
# create a list containing the usernames
# ask user to input their username
# check if the username exists in the list
# if it exists, print Login Success
# if it does not exist, print Login Failed

Name = ["Ram","Raj","Manjil","sita","gita"]

I = str(input("Enter your name : "))

if I in Name:
    print("Login Success !!")
else :
     print("Login Fail!!")    