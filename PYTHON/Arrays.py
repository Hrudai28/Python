# 1. Write a function to add integer values of an array 
arr = [10,20,30,40,50]
sum = 0
for i in range(0,len(arr)):
    sum+=arr[i]
print("sum of the array:", sum)



# 2. Write a function to calculate the average value of an array of integers 
def cal_average(num):
    sum_num = 0
    #Loop through the array to average value of elements 
    for i in num:
        sum_num = sum_num + i          
    avg = sum_num / len(num)
    return avg
print("The average is", cal_average([10,40,90,145,189]))



# 3. Write a program to find the index of an array element 
arr = [1,2,5,6,3,7,8,4,9]
i = arr.index(3)
print("Index of 3:", i)
i = arr.index(9)
print("Index of 9:", i)
 
 
 
#4. Write a function to test if array contains a specific value 
def check_value(arr, value):   # function definition
    for i in arr:
        if i == value:         # compare each value
            return True
    return False
numbers = [1,2,3,4,5,6,7,8,9,33,44,55,76,87,98,22,55,90]   # array elements
n = int(input("Enter the Number:"))                    # value to search
r = check_value(numbers, n)
if r == True:
    print(n, "Value exists")
else:
    print(n, "Value NOT exists")
    

#5. Write a function to remove a specific element from an array 
arr = [1,2,3,4,5,6,7,8,9,0]
arr.remove(0)
print(arr)


#6. Write a function to copy an array to another array 
arr1 = [10,20,'string','JALA', 20,50]
arr2 = []
arr2 = arr1.copy()
print(arr2)



#7. Write a function to insert an element at a specific position in the array 
arr = [10,15,20,30,35,40,45,50]
print("Original Array:", arr)
arr.insert(3,25)
arr1 = arr.copy()
print("New Array:", arr1)



#8. Write a function to find the minimum and maximum value of an array 
arr = list(map(int, input("Enter numbers:").split()))
min = arr.index(min(arr))
print("Minimum Value:", min)
max = arr.index(max(arr))
print("Maximum Value:", max)



#9. Write a function to reverse an array of integer values 
arr = list(map(int,input("Enter the values:").split()))
rev = []
i = len(arr) - 1
while i >= 0:
    rev.append(arr[i])
    i -= 1
print("Original Array:", arr)
print("Reversed Array:", rev)



#10. Write a function to find the duplicate values of an array 
arr = list(map(int,input("Enter the values:").split()))
#Using loop to check duplicate values in array
for i in range(0,len(arr)):
    for k in range(i + 1,len(arr)):
        if arr[i] == arr[k]:
            print("Duplicate element in given array:",arr[k])



#11. Write a program to find the common values between two arrays 
arr1 = list(map(int, input("Enter first array: ").split()))
arr2 = list(map(int, input("Enter second array: ").split()))
c = []   # to store common values
i = 0
while i < len(arr1):
    j = 0
    while j < len(arr2):
        if arr1[i] == arr2[j]:   
            k = 0               # check if already added to common list to avoid duplicates
            exists = False
            while k < len(c):
                if c[k] == arr1[i]:
                    exists = True
                    break
                k += 1
            if exists == False:
                c.append(arr1[i])
        j += 1
    i += 1
print("Common values between two arrays:", c)



#12. Write a method to remove duplicate elements from an array 
arr = list(map(int, input("Enter the values:").split()))
unique = []
i = 0
while i < len(arr):
    j = 0
    f = False
    while j < len(unique):
        if unique[j] == arr[i]:
            f = True
            break
        j += 1
    if f == False:
        unique.append(arr[i])
    i += 1
print("After removing duplicates:", unique)




#13. Write a method to find the second largest number in an array 
arr = [100,200,300,400,500,600,800,700,1000,900]
L=arr[0]
S=arr[0]
i=1
while i<len(arr):
    if arr[i]>L:
        S=L
        L=arr[i]
    else:
        if arr[i]>S and arr[i]!=L:
            S=arr[i]
    i+=1
print("Second largest number is:", S)



# 15. Write a method to find number of even number and odd numbers in an array 
arr = list(map(int,input("Enter the values:").split()))
even=0
odd=0
i=0
while i<len(arr):
    if arr[i]%2 == 0:
        even+=1
    else:
        odd+=1
    i+=1
print("Even numbers in array:", even)
print("Odd numbers in array:", odd)


#16. Write a function to get the difference of largest and smallest value 
def d(arr):
    largest = arr[0]
    smallest = arr[0]
    i = 1
    while i < len(arr):
        if arr[i] > largest:
            largest = arr[i]
        if arr[i] < smallest:
            smallest = arr[i]
        i += 1
    diff = largest - smallest
    return diff
arr = list(map(int, input("Enter array elements: ").split()))
result = d(arr)
print("Difference between largest and smallest:", result)


# 17. Write a method to verify if the array contains two specified elements(12,23) 
arr = [10,12,23,45,67,89,90]
f12 = False
f23 = False
for i in arr:
    if i == 12:
        f12 = True
    if i == 23:
        f23 = True
if f12 and f23:
    print("Elements exits")
else:
    print("Not Found")
    
    

# 18. Write a program to remove the duplicate elements and return the new array 
arr = list(map(int, input("Enter array elements: ").split()))
unique = []   # New array to store unique elements
i = 0
while i < len(arr):
    j = 0          
    found = False
    while j < len(unique):
        if arr[i] == unique[j]:
            found = True
            break
        j += 1
    if found == False:
        unique.append(arr[i])
    i += 1
print("Array after removing duplicates:", unique)