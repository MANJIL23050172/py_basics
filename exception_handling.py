#try block must have a except block 
#try block contain those block of code that may generate exception 
#except block contain those lines of code that are executed when a exception occur
'''try: 
    a = int(input("entr your number : "))
    
except:
    print("hello")
try :   
    print(a)
except:
    print("anot define")  
  
try: 
    a = int(input("entr your number : "))
    print(b)#not defined
    
except ValueError:
    print("value error")
except NameError:
    print("name error")
except:
    print("except")
'''
'''
try:
    a=int(input("enter first num:")) 
    b=int(input("enter second num:")) 
    op = input("operators(+,-,*,/):")
    
    if op == "+":
        print(a+b)
    elif op=="-":
        print(a-b)
    elif op=="*":
        print(a*b)
    elif op == "/":
        print(a/b)
except:
    print("your giver value are invalid please provide only number or right operators(+,-,*,/)")    
'''
#create a list 
# get a index to a user
#print the data form the index  given by user  
#handle exception if required 

a=["a","b","d","f"]

user_input=input("enter index : ")
input_num:a.append(user_input)
print()