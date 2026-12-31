class Animal:
    def show(self):
        print("I am Animal")

class Dog(Animal):
    def display(self):
        print("I am dog")
        super().show()

s1 = Dog()
s1.display()  
s1.show()         
