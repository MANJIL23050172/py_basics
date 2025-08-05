# create a dictionary that contains name and password, name as key and password as value
# {"dia":"dia123","ram":"ram123"}
# ask user to input their username and password
# check if the user data exist in the dictionary
# if it exist, print Login Success
# else print Login Failed
dict = {
    "ram": "ram123",
    "raj":"raj1",
    "shyam":"shyam0",
}

user = str(input("Enter Username : "))
pas = str(input("Enter Password : "))

if user in dict and dict[user] == pas:
    print("Login Success")
else:
    print("Login Failed")