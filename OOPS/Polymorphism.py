# Polymorphism

class A:
    def sound(self):
        print("I am first Class")
class B:
    def sound(self):
        print("I am Second Class")  
class C:
    def sound(self):
        print("I am Third Class")  

A1=A()
B1=B()
C1=C()

A1.sound()
B1.sound()
C1.sound()


# method overriding...(We need Inheritance)

class A:
    a=5
    def __init__(self,Name):
        self.Name=Name

    def sound(self):
        print(f"I am {self.Name}")

class B(A):
    b=11
    def sound(self):
        super().sound()
        print(f"I am {self.Name} and this is all we have")

obj=B("Gagan")
obj.sound()        

