'''
# todo:
# get two number from user
# check which number is greater
# if 1st number is greater print 1st number is greater
# if 2ns number is greater print 2nd number is greater

user_1=int(input("Enter your number 1 :"))
user_2=int(input("Enter your number 2 :"))

if user_1 > user_2:
    print("Number 1 is greatert ")
else:
    print("Number 2 is greatert ")
''' 
    
#fruits = ("apple","banana","orange","papaya","dog","kiwi","watermelon")
# update the tuple of the odd value with the name of fruit
# print the updated tuple   
fruits = ("apple","banana","orange","papaya","dog","kiwi","watermelon")
L = list(fruits)
L[4]="mango"
fruits = tuple(L)
print(fruits)