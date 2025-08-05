# SPR
# two user
# get input from user 1(s,p,r)
# get input from user 2
# if input of user 1 and 2 are same, print(tie)
# if input of user 1 is r and if input of user 2 is p[print user 2 wins], elif input of user 2 is s, print(User 1 wins)
# if input of user1 is p and if input of user 2 is r, elif input of user 2 is s, print(statement)
# if input of user 1 is s and if input of user 2 is p, elif input of user 2 is r, print (statement)

user_1 = str(input("user_1 choose(s,p,r):"))
user_2 = str(input("user_2 choose(s,p,r):"))

if user_1 == user_2 :
    print("It's a tie!")

if user_1 == "r" and user_2 == "p" :
    print("User 2 wins!")
elif user_2 == "s":
    print("User 1 wins!")
if user_1 == "p" and user_2 == "r":
    print("User 1 wins!")
elif user_2 == "s":
   print("User 1 wins!")
if user_1 == "s" and user_2 == "p":
    print("User 1 wins!")
elif user_2 == "r":
    print("user 2 wins! ")


        
   
    