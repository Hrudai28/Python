 # 1. Write a class with a default constructor, one argument constructor and two argument constructors. Instantiate the class to call all the constructors of that class from a main lass
class Const:
    def __init__(self, a=None, b=None):
        if a is None and b is None:
            print("Default Constructor Called")
        elif a is not None and b is None:
            print("One Argument Constructor Called: Value = ",a)
        else:
            print("Two Argument Constructor Called: Values =",a,",",b)
class MainClass:
    def main(self):
        obj1 = Const()
        obj2 = Const(10)
        obj3 = Const(20,30)
run = MainClass()
run.main() 

# 2. Call the constructors(both default and argument constructors) of super class from a child class 
class Parent:
    def __init__(self):
        print("Parent Default Constructor")
    def __init__(self, value=None):
        if value is None:
            print("Parent Default Constructor")
        else:
            print("Parent Argument Constructor, value =", value)
class Child(Parent):
    def __init__(self):
        super().__init__()
        super().__init__(100)
        print("Child Constructor")
obj = Child()


# 3. Apply private, public, protected and default access modifiers to the constructor 
class Demo:
    def __init__(self):
        print("Public Constructor called")
    def _protected_constructor(self):
        print("Protected Constructor called")
    def _private_constructor(self):
        print("Pribvate Constructor called")
    def default_constructor(self):
        print("Default Constructor caleed")
    def call_private(self):
        self._private_constructor()
obj = Demo()
obj._protected_constructor()
obj.default_constructor()
obj.call_private()


# 4. Write a program which illustrates the concept of attributes of a constructor. 
class Student:
    def __init__(self,name,roll,branch):
        self.name = name
        self.roll = roll
        self.branch = branch
    def display(self):
        print("Name of Student:", self.name)
        print("Roll no of Student:", self.roll)
        print("Branch of Student:", self.branch)
student1 = Student("JALA", 69,"IT")
student1.display()