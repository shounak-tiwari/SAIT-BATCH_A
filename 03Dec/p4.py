class Student:
    def __init__(self,rollno):
        self.rollno = rollno
    
class Exam(Student):
    def  __init__(self, rollno,marks):
        self.marks = marks
        super().__init__(rollno)
    
class Result(Exam):
    def  __init__(self, rollno, marks):
        super().__init__(rollno,marks)
        print(marks)
        self.percentage = (sum(self.marks) / len(marks))
    def result(self):
        print(self.percentage)
        

R =Result(1001,[10,20,30,40,50])
R.result()