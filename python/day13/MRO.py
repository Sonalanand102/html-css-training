# Method Resolution Order (MRO): When multiple parent classes contain methods with the same name, Python needs a rule to decide which method to use.

class A:

    def show(self):
        print("Class A")

class C(A):

    def show(self):
        print("Class C")

class B(A):

    def show(self):
        print("Class B")


class D(C, B):

    def show1(self):
        print("Class D")
    
class E(D):

    def show1(self):
        print("Class E")

obj = E()

obj.show()

print(E.mro())

# Python follows its MRO to find the method, using the C3 linearization algorithm.
