class A:
    def show(self):
        print("class A")
class B:
    def show(self):
        print("class B")
class C(A,B):
    pass

C_Obj = C()
C_Obj.show()
print(C_Obj.__mro__)