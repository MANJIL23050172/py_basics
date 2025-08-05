# Task(Exam evaluator)
# get exam marks from user, 
# if the mark of the user is greater than 90 and less than 100, print a statement
#  if the mark of the user is greater than 80 and less than 90, print another statement
# if the mark of the user is greater than 70 and less than 80 , print a statement
#  if the mark of the user is greater than 60 and less than 70, print a statement
# if the mark of the user is greater than 50 and less than 60, print a statement
# if the mark of the user is greater than 40 and less than 50, print a statement
# if the mark of user is less than 40, print a statement

M = int(input("Enter your marks : "))
if M > 90 and M <= 100 :
    print("You have scored A + ")

elif  M > 80 and M <= 90 :
    print("You have scored A")
elif  M > 70 and M <= 80 :
    print("You have scored B")
elif  M > 60 and M <= 70 :
    print("You have scored C")
elif M > 50 and M <= 60 :
    print("You have scored D")
elif  M > 40 and M <= 50 :
    print("You have scored E")
elif  M < 40 and M >=0 :
    print("You have have failed the exam ")
else:
    print("Invalid marks")