# Task (Banking)
# create a dictionary that contains username as key and password as value {dia: dia123}
# create a dictionary that contains usename as key and balance as value {dia:50000}
# get username and password from user
# check if the user exists in the dictionary and if password is correct
   # if the user exists and password is corrent, print("Login")
   
   # show them 3 options,1. show balance, 2. add balance, 3. withdraw balance
   # if choice is 1, show the initial balance of the user
   # if choice is 2, ack how much amount to add in the account, and add amount with the initial balance
   # if choice is 3, ask how much amount to withdraw from the account, if the amount is less than the initial balance then subtract, if not print insufficient balance
# if user is does not exist, print("Invalid credential")

userdata = {"ram":"ram123","shyam":"123","hari":"123"}
balance = {"ram":50000, "shyam": 6000, "hari":15000}

# if username in userdata and userdata[username] == password:
#    print("Login")
#    choice = input("1. Show balance 2. Add Balance 3. Withdraw Balance >>")
#    if choice == "1":
#       amt = balance[username]
#       print("Your balance is: ",amt)

#    elif choice == "2":
#       amt = int(input("Amount to add:"))
#       init = balance[username]
#       total = amt + init
#       print(f"Total is amount {total}")

#    elif choice == "3":
#       amt = int(input("Amount to withdraw:"))
#       init = balance[username]
#       if amt > init:
#          print("Insufficient balance")
#       else:
#          init = init - amt
#       print(f"Your total is amount {init}")
# else:
#    print("Invalid credential")

# implement loop, exception handling and convert it to functions

import json

choice = input("Login/Register: ").lower()
if choice == "register":
   username = input("Username: ")
   password = input("Password: ")
   a = {username:password}
   b = json.dumps(a)     # convert dict to json

   f = open("user_data.txt","a")
   f.write(b + ',')
   f.close()

elif choice == "login":
   username = input("Username:")
   password = input("Password: ")
   login = False
   f = open("user_data.txt","r")
   a = f.read().split(",")   # covernt string data to list
   for i in a:
      if i != '':
         json_i = json.loads(i)  # convert json to dict
         if  username in json_i and json_i.get(username) == password:
            login = True
         else:
            print("Invalid credential")
   
   if login:
      print("Login")
      choice = input("1. Show balance 2. Add Balance 3. Withdraw Balance >>")
      if choice == "1":
         amt = balance[username]
         print("Your balance is: ",amt)

      elif choice == "2":
         amt = int(input("Amount to add:"))
         init = balance[username]
         total = amt + init
         print(f"Total is amount {total}")

      elif choice == "3":
         amt = int(input("Amount to withdraw:"))
         init = balance[username]
         if amt > init:
            print("Insufficient balance")
         else:
            init = init - amt
         print(f"Your total is amount {init}")


   # if username in a:
   #    print("Login Successfull")
   # else:
   #    print("Invalid credentials.")
# json_i[username] == password