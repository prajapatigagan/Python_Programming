class Animal:
    a=5   #class Attribute
    def __init__(self,Name):
        self.Name=Name  #object/instance Attributes

    def hello(self):   #instance/object method
        print(f"How are you {self.Name}")

    @ classmethod
    def hay(cls):   #class method
        print(f"Hello hay {cls.a}") 

    @staticmethod
    def static():
        print("Hello I am Static method")          

s1=Animal("Dog")
print(s1.a)
s1.hello()
s1.hay()  

s1.static()