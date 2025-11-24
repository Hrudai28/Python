#1. Write a program to print  “Bright IT Career”  ten times using for loop 
str = input("Enter the String:")
i = 0
for i in range(10):
    print(str)
    
    
    
#2. Write a program to print 1 to 20 numbers using the while loop
n = 1
while n<=20:
    print(n)
    n+=1



#3. Write a program to equal operator and not equal operators 
A = int(input("Enter the value of A:"))
B = int(input("Enter the value of B:"))
print(A == B)
print(A != B)



#4. Write a program to print the odd and even numbers
n = 1
print("Even Numbers:")
while n<=20:
    if n%2==0:
        print(n)
    n+=1
n=1
print("Odd Numbers:")
while n<=20:
    if n%2==1:
        print(n)
    n+=1



#5. Write a program to print largest number among three numbers. 
A = int(input("Enter the value of A:"))
B = int(input("Enter the value of B:"))
C = int(input("Enter the value of C:"))
if A >= B and A >= C:
    print("A is the largest")
elif B >= A and B >= C:
    print("B is the largest")
elif C >= A and C >= B:
    print("C is the Largest")
else:
    print("No Number is Largest")
    


#6. Write a  program to print even number between 10 and 20 using while 
n = 10
while n <= 20:
    if n%2 == 0:
        print(n)
    n=n+1
    
    
#7. Write a program to print 1 to 10 using the do-while loop statement. 
n = 1
while True:      # loop runs at least once
    print(n)
    n = n + 1
    if n > 10:   # exit condition
        break




#8. Write a program to find Armstrong number or not 
n = int(input("Enter a number: "))
t = n
r = 0
while t > 0:         # loop runs until digits finish
    d = t % 10   # extract last digit
    cube = d ** 3 # manual cube operation
    r = r + cube
    t = t // 10   # remove last digit manually
if r == n:
    print(n, "is an Armstrong number")
else:
    print(n, "is not an Armstrong number")
    
    
    
#9. Write a program to find the prime or not. 
n = int(input("Enter value of n:"))
if n>1:
    for i in range(2,n):
        if n%i == 0:           #if divisible then not a prime
            print("Not a Prime Number")   
            break
    else:
        print("Prime Number")
else:
    print("Not a Prime Number")
    
    
    
    
#10. Write a program to palindrome or not. 
n = int(input("Enter a number: "))
t = n
r = 0
while t > 0:
    d = t % 10           # extract last digit
    r = (r * 10) + d    # build reversed number manually
    t = t // 10           # remove last digit
if r == n:
    print(n, "is a Palindrome number")
else:
    print(n, "is not a Palindrome number") 
    
    

#11. Write a program to check whether a number is EVEN or ODD using switch 
A = int(input("Enter the value of A:"))
result = A % 2
match result:
    case 0:
        print("Even Number")
    case 1:
        print("Odd Number")
        
         
         
        
#12. Write a program to print gender (Male/Female) program according to given M/F using switch 
ch = input("Enter the Charater: ")    # Manually assign character (use M or F)
match ch:                             # switch-like statement
    case 'M':
        print("Male")
    case 'F':
        print("Female")
    case _:
        print("Invalid Input")