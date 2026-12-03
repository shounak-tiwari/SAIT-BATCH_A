# Create a Student class with attributes and a method to display them.
#self : it it use for track the current active object 
class Student:
    def __init__(self):
        self.name =  input("Enter the name  : ")
        self.enrollment =  input("Enter the enrollment :  ")
        self.depart =  input("Enter the department :  ")
        
    def output(self):
        print(f"The name of student  {self.name}")
        print(f"The enrollment of student  {self.enrollment}")
        print(f"The department of student  {self.depart}")
    
stud1 = Student()
stud1.output()