# 1. Define a static variable and access that through a class  
class Class:
    count = 0
print("Static variable count:", Class.count)
Class.count = 10
print("Updated static variable count:", Class.count)


# 2. Define a static variable and access that through a instance 
class Class:            #defining static variable
    count = 0               #inside the class but outside any method
obj1 = Class()
obj2 = Class()                  # two objects to access SV
print("Acess through obj1:", obj1.count)
print("Acess through obj2:", obj2.count)        #py allows them to access static varibale via an instance
obj1.count=5            #modify varibale throug instance
print("obj1 count:", obj1.count)            #output change
print("class.count:", Class.count)



#3. Define a static variable and change within the instance 
class Class:
    count = 0
obj1 = Class()
obj2 = Class()
print("Initial value:", obj1.count)
print("Initial value:", obj2.count)
obj1.__class__.count = 10
print("obj1.count:", obj1.count)
print("obj2.count:", obj2.count)
print("Class.count:",Class.count)



# 4. Define a static variable and change within the class 
class Class:
    count = 0
    def c_count(self, value):
        Class.count = value
obj1 = Class()
obj2 = Class()
print("Initial count:", Class.count)
obj1.__class__.count = 10
print("obj1.count:", obj1.count)
print("obj2.count:", obj2.count)
print("Class.count:",Class.count)
