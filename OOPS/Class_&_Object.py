# Class and Object...

class Student:
    a=5
    def bags(self):
        print("Books--> Math,English,Computer")


print("direct:",Student.a)
s1=Student()
print("Use Object:",s1.a)
s1.bags()



# Contructor..

class Student:
    def __init__(self, Name, Age):
        self.Name=Name
        self.Age=Age

    def display(self):
        print(self.Name,self.Age)

s2=Student("GAGAN",21)
print(s2.Name)
print(s2.Age)
s2.display()


# Default Constructor..
class Bag:
    def __init__(self):
        self.book1="English"
        self.book2="Math"

    def display(self):
        print(self.book1,self.book2)    

s2=Bag()
s2.display()
# perameterzed constructor..

class Student:
    def __init__(self,Name,Age):
        self.Name=Name
        self.Age=Age

    def Display(self):
        print(self.Name,self.Age)    

S1=Student("Gagan",21)
S1.Display() 