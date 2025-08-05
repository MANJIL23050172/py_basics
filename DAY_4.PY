#Slicing Index 
'''a= "hello everyone"1
#a[starting index:end_index + 1]
print(a[2])
print(a[0:5])
print(a[:5])
print(a[5:])
print(a[6:11])
print(a[0:-0])


#list
a=["a","b","c","d","e",5,10]

print(a[3])
print(a)
a[3] = "apple"
print(a) #mutable update the data in index 
'''

#AGE 

age = int(input("age: "))
if age >18 :
    a = input("Do you have Liecence?(y/n):")
    if a == "y":
        print("you can drive")
    else:
        print("you are not allowed  to drve ")

else:
    print("You are minor (under 18 yrs )")
            
