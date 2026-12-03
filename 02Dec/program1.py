class Employee:
    def __init__(self,name , employeeid,basicsalary,department,bonus=2000):
        self.name  = name
        self.employeeid =employeeid
        self.basicsalary = basicsalary
        self.department  = department 
        self.bonus = bonus
    def display(self):
        print("id of employee : ",self.employeeid)
        print("Name of employee : ",self.name)
        print("salary basic of employee : ",self.basicsalary)
        print("department of employee : ",self.department)
        print("bonus of employee : ",self.bonus)
    def calculate(self):
        print("salary : ",self.basicsalary+self.bonus)
    def update_bouns(self,amt):
        self.bonus = amt 
        print("new updated bonus : ",self.bonus)
    
obj1 = Employee('mr.x',101,1200,'cse')
obj2 = Employee('mr.y',102,1500,'cse',5000)

obj1.display()
obj1.update_bouns(3000)
obj1.display()