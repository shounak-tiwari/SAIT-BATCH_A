# constructor : 
# types : 
    # a. default constructor 
    # b. parameterise constructor 
    # c. copy constructor 
# instace of attributes 
class Employee:
    def __init__(self):
        print("Address of self : ",id(self))
        self.name = input("Enter the value ")
obj1 = Employee()
print("Address of object 1 : ",id(obj1))
obj2 = Employee()
print("Address of object 2 : ",id(obj2))
print(obj2.name)
print(obj1.name)