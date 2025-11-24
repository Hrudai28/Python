# Super class
class Super:
    # constructor
    def __init__(self, var1, var2, var3): 
        self.var1 = var1          # public
        self._var2 = var2         # protected
        self.__var3 = var3        # private
    # public member function  
    def displayPublicMembers(self):
        print("Public Data Member:", self.var1)
    # protected member function  
    def _displayProtectedMembers(self):
        print("Protected Data Member:", self._var2)
    # private member function  
    def __displayPrivateMembers(self):
        print("Private Data Member:", self.__var3)
    # public member function to access private members
    def accessPrivateMembers(self):    
        self.__displayPrivateMembers()
# Derived class
class Sub(Super):
    # constructor
    def __init__(self, var1, var2, var3):
        Super.__init__(self, var1, var2, var3)
    # public member function to access protected members
    def accessProtectedMembers(self):
        self._displayProtectedMembers()
# creating object of derived class
obj = Sub("JALA", 2025, "JALA !")
# calling public methods
obj.displayPublicMembers()
obj.accessProtectedMembers()
obj.accessPrivateMembers()
# Object accessing protected member directly (allowed, but not recommended)
print("Object is accessing protected member directly:", obj._var2)
# Object cannot access private member directly (will generate AttributeError)
# print(obj.__var3)  # Uncommenting this line will cause an error
