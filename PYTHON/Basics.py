#Write a program to print your Name
print("Hrudai")



# Write a program for a Single line comment and multi-line comments.

# Read the input from the user
# Perform some operations on the input data
# Output the result
print("Multi-line commenting")



# Define variables for different Data Types int, Boolean, char, float, double and print on the Console.
a = 10
b = True
c = 'A'
d = 10.5
e = 20.12345
print(a, type(a))
print(b, type(b))
print(c, type(c))
print(d, type(d))
print(e, type(e))



#Define the local and Global variables with the same name and print both variables and understand the scope of the variables 
name = "global variable"                   # defining Global Variable
def show():                                # defining a function
    name = "local variable"                #defining Local Varible    
    print("Inside function:", name)
show()
print("Outside function:", name)           # local variable can override the global variable inside the fucntion, but outside it remains the same