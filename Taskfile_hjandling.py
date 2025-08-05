ask=input("Login or registar (login/register):")
if ask=="register":
    name= input("rtegister your name :")
    f =open("file.txt","a")
    f.write(name)
    f.close
elif ask=="login":
    login=input("login your name :")
   
    if login in a:
        f =open("file.txt","a")
        a=f.read()
        print("login sucessful!!")
    else:
        print("login failed!!")
    f.close()   
else:
    print("invalid input")