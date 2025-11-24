# 1. Write a program to read text file 
with open("file.txt","r") as file:
    content = file.read()
print("File content")
print(content)


# 2. Write a program to write text to .txt file using InputStream 
file = open("file2.txt","w")
t = input("Enter text to write to file:")
file.write(t)
file.close()
print("text has written successfully.")


# 3. Write a program to read a file stream 
# Open the file in read mode
file = open("file2.txt", "r")  # "r" mode for reading
print("Reading file stream:")
char = file.read(1)  # read the first character
while char != '':    # loop until end of file
    print(char, end='')  # print each character without adding extra newline
    char = file.read(1)  # read next character
# Close the file
file.close()


# 4. Write a program to read a file stream supports random access 
file = open("file3.txt","r")
print("Reading first 10 characters:")
file.seek(0)
data = file.read(10)
print(data)
print()
print("Reading from 5th character till next 10 charaters:")
file.seek(5)
data = file.read(10)
print(data)
print()
print("Reading from 15th position till end:")
file.seek(15)
data = file.read()
print(data)
print()


# 5. Write a program to read a file a just to a particular index using seek() 
file = open("file3.txt","r")
index = int(input("Enter the index to start reading from:"))
file.seek(index)
content = file.read()
print("Content from index",index, "is:")
print(content)
file.close()


# 6. Write a program to check whether a file is having read access and write access permissions 
file_path = "file3.txt"
try:
    file = open(file_path,"r")
    print("Read access: Allowed")
    file.close()
except:
    print("Read access: Denied")
try:
    file = open(file_path,"w")
    print("Write access: Allowed")
    file.close()
except:
    print("Write access: Denied")