class A:
    def fun(self):
        print("hello im class A ")
class B(A):
    def fun(self):
        print("hello im class B ")
    
obj_B = B()
obj_B.fun()