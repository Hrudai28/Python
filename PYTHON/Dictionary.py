# 1. Create a Dictionary with at least 5 key value pairs of the Student ID and Name
Students = {
    100: "Harry",
    101: "Sejal",
    102: "Kapoor",
    103: "Mahesh",
    104: "Amit"
}
print("Student Details:")
print(Students)


# 1.1  Adding the values in dictionary
Students[105] = "Vikram"
Students[106] = "Ram"
print(Students)


# 1.2 Updating the values in dictionary 
Students[101] = "Teju"          #updating value for the key 101
print(Students)


# 1.3 Accessing the value in dictionary 
print(Students[101])


# 1.4  Create a nested loop dictionary  # 1.5 Access the values of nested loop dictionary 
students = {
    1: {"name": "JALA", "age": "20", "Course": "BCA"},
    2: {"name": "John", "age": "22", "Course": "B.Tech"},
    3: {"name": "Jai", "age": "25", "Course": "B.Com"},   
}
print(students[2]["name"])
print(students[3]["Course"])


# 1.6 Print the keys present in a particular dictionary 
Student = {
    "name": "Arthi",
    "age" : 20,
    "course" : "B.Tech",
    "city" : "Hyderabad"
}
print(Student.keys())


# 1.7 Delete a value from a dictionary 
del Students[100]
print(Students)