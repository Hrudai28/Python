# 1. Write a program to generate Arithmetic Exception without exception handling 
a = 1
b = 0
c = a/b
print(c)
print("Executed")


# 2. Handle the Arithmetic exception using try-catch block 
a = 1
b = 0
try:
    c = a/b
    print(c)
except:
    print("Arithmetic Exception")
print("Executed Successfully")


# 3. Write a method which throws exception, Call that method in main class without try block 
def Demo():
    print("HII")
    raise ArithmeticError("Exception thrown from Demo")
def main():
    Demo()
    print("End")
main()



# 4. Write a program with multiple catch blocks 
try:
    a = int(input("Enter the value:"))
    b = int(input("Enter the value:"))
    res = a/b
    print("Result =",res)
except ZeroDivisionError:
    print("ERROR: Division by zero is not allowed")
except ValueError:
    print("ERROR: Please enter valid numeric values")
except Exception as e:
    print("Some other error occurred:", e)
print("END")



# 5. Write a program to throw exception with your own message 
def Age(age):
    if age < 18:
        raise Exception("Age must be 18 or above for driving license!")
    else:
        print("Eligible!")
age = int(input("Enter age:"))
Age(age)


# 6. Write a program to create your own exception 
class InvalidAgeException(Exception):
    pass
def Age(age):
    if age < 18:
        raise InvalidAgeException("Custom Message: Age must be 18 or above for vote!")
    else:
        print("You are Eligible!")
age = int(input("enter the age:"))
Age(age)
print("Executed")


# 7. Write a program with finally block 
try:
    a = int(input())
    b = int(input())
    c = a/b
    print("Result = ", c)
except ZeroDivisionError:
    print("ERROR: Cannot divide by zero")
finally:
    print("Executes always!")
    

# 8. Write a program to generate Arithmetic Exception 
a = 1
b = 0
c = a/b
print("Result =", c)


# 9. Write a program to generate FileNotFoundException 
file = open("file4.txt", "r")
print(file.read())
file.close()


#10. Write a program to generate ClassNotFoundException 
try:
    from test import MyClass   # file or class doesn't exist
    obj = MyClass()
except ImportError:
    print("Error: Class could not be imported (similar to ClassNotFoundException)")


# 11. Write a program to generate IOException 
try:
    file = open("file4.txt", "r")
    data = file.read()
    file.close()
except OSError:
    print("IO Error occurred: file not found")
    

# 12. Write a program to generate NoSuchFieldException 
class Student:
    def __init__(self,name):
        self.anme = "JALA"
obj = Student()
print(obj.age)    