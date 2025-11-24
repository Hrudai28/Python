#   Write a function for arithmetic operators(+,-,*,/) 
A = int(input("Enter the value of A:"))
B = int(input("Enter the value of B:"))
print("Addition of A,B is:", A+B)
print("Subtraction of A,B is:", A-B)
print("Mutliplication of A,B is:", A*B)
print("Division of A,B is:", A/B)
print("Modulus of A,B is:", A%B)
print("Floor Division of A,B is:", A//B)


#  Write a method for increment and decrement operators(++, --) 
N = int(input("Enter the number:"))
N+=1
print("After Increment:", N)
N-=1
print("After Decrement:", N)


#  Write a program to find the two numbers equal or not. 
A = int(input("Enter the value of A:"))
B = int(input("Enter the value of B:"))
if A==B:
    print("Both are same")
else:
    print("Both are not same")
    
    
#  Write a program for relational operators (<,<==, >, >==) 
A = int(input("Enter the value of A:"))
B = int(input("Enter the value of B:"))
print("A<B:", A<B)
print("A>B:", A>B)
print("A<=B", A<=B)
print("A>=B", A>=B)
print("A==B:", A==B)
print("A!=B:", A!=B)


#  Write a program Print the smaller and larger number 
A = int(input("Enter the value of A:"))
B = int(input("Enter the value of B:"))
if A > B:
    print("Larger number between A & B:", A)
    print("Smaller number between A & B:", B)
elif B > A:
    print("Larger number between A & B:", B)
    print("Smaller number between A & B:", A)
else:
    print("Both numbers are equal.")