#file handling create , edit , delete ,modification of the file programatically
# reads tyhe content from the file , if no file found in gives error 
f = open("file.txt","r")
a = f.read()
print(a)
f.close()

#write content in the file write mode("w") it  override the previous content of the file 
# if no file found then new file is created and content is written 
f = open("file.txt","w")
f.write("this is new me ")
f.close()
#append mode write data in the files , createw new file  if no file name is found it adds the data to previous data 
f = open("file.txt","a")