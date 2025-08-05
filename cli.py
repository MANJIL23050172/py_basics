# E-com CLI Application - function based

# choice to login/register
# if choice is register, ask for users' username, password,user_type(buyer/seller) and store it in a file
# if choice is login, ask for users' username, password
# check if the user exists in the database(file), if yes get the user_type of the login user
# if user is seller, show them 2 option: add_product(get products:name, desciption, price, seller_name from user) store in a file, view_your_product(show the product that are added by the current user)
# if user is buyer, show them 2 option: show_product(display all the product), buy_product(product_name, quantity) and print out the total amount
import json

def add_product(username):
   name = input("Product Name:")
   description = input("Product Description:")
   price = input("Product Price:")
   
   data = {
      "name":name,
      "description":description,
      "price":price,
      "seller":username
   }
   
   f = open("product.txt","a")
   json_data = json.dumps(data)
   f.write(json_data + "-")
   f.close()

def view_your_product(username):
   f = open("product.txt","r")
   a = f.read().split('-')
   f.close()
   for i in a:
      if i != '':
         data = json.loads(i)
         if data.get('seller') == username:
            print(data)

def view_all_products():
   f = open("product.txt","r")
   a = f.read().split("-")
   f.close()
   for i in a:
      print(i)

def buy_product():
   f = open("product.txt",'r')
   a = f.read().split('-')
   f.close()
   print(a)
   product = input("Product to buy:")
   quantity = int(input("Quantity:"))
   for i in a:
      if i != '':
         data = json.loads(i)
         if data.get('name') == product:
            price = int(data.get('price'))
            total = price * quantity
   
   print("Total Price: ", total)

def register():
   username = input("Enter your username: ")
   password = input("Enter your password: ")
   usertype = input("Enter usertype(buyer/seller): ")
   
   data = {
      "username": username, 
      "password":password, 
      "usertype": usertype
      }
   f = open("eregister.txt",'a')
   json_data = json.dumps(data)
   f.write(json_data + "-")
   f.close()

def login():
   username = input("Enter your username: ")
   password = input("Enter your password: ")
   login = False
   f = open("eregister.txt",'r')
   a = f.read().split('-')
   for i in a:
      if i != '':
         data = json.loads(i)   # {"username": "dia", "password": "123", "usertype": "seller"}
         if username == data.get("username") and password == data.get('password'):
            print("Login Successfull")
            usertype = data.get('usertype')
            login = True
   
   if login:
      if usertype == "seller":
         print("Seller Options:")
         choice = input('''1. Add product \n 2. View your product \n Enter your choice: ''')
         if choice == "1":
            add_product(username)
         elif choice == "2":
            view_your_product(username)
      
      elif usertype == "buyer":
         print("Buyer Options:")
         choice = input('''1. View all products \n 2. Buy product \n Enter>>''')
         if choice == "1":
            view_all_products()
         elif choice == "2":
            buy_product()

choice = input("Enter Login or Register: ").lower()
if choice == "register":
   register()
elif choice == "login":
   login()