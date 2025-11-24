# 1. Write two methods with the same name but different number of parameters of same type and call the methods
class Add:
    def add(self,a,b,c=None):
        if c is None:
            print("sum of two no's:",a+b)
        else:
            print("sum of three no's:", a+b+c) 
obj = Add()
obj.add(10,20)
obj.add(10,20,30)


# 2. Write two methods with the same name but different number of parameters of different data type and call the methods 
class Numbers:
    def show(self,a=None,b=None):
        if b is None and type(a) == str:
            print("String parameter:", a)
        elif type(a) == int and type(b) == int:
            print("Sum of integers:", a+b)
        else:
            print("Invalid Format")
obj = Numbers()
obj.show("hello")
obj.show(10,69)



# 3. Write two methods with the same name and same number of parameters of same type  
class Hi:
    def show(self, a, b):
        print("First Man:", a, b)
    def show(self, a, b):
        print("Second Man:", a,b)
obj = Hi()
obj.show(69,96)