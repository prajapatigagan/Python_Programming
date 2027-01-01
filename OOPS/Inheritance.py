# Example 1 ...

class Animal:
    def show(self):
        print("I am Animal")

class Dog(Animal):
    def display(self):
        print("I am dog")
        super().show()  # Target of parents class...

s1 = Dog()
s1.display()  
s1.show()         

# Example 2...
# Single Label Inheritance....
class BagFactory:
    def __init__(self,material,zips,pockets):
        self.material=material
        self.zips=zips
        self.pockets=pockets

    def details(self):
        print("Your Bag Details are:")
        print(self.material)
        print(self.zips)
        print(self.pockets)

class Rebook(BagFactory):
    def __init__(self, material, zips, pockets,color):
        super().__init__(material, zips, pockets) 
        self.color=color

    def details(self):
        print(self.color)
        return super().details()    

s1=Rebook("Leather",5,5,"black")
s1.details()

s2=BagFactory("Polyster",4,2)
s2.details()


# Multiple Inheritance...

class A:
    def __init__(self,Name,Age):
        self.Name=Name
        self.Age=Age

    def show1(self):
        print(self.Name) 
        print(self.Age)

class B:
    def __init__(self,city,state):
            self.city=city
            self.state=state
    
    def show2(self):
            print(self.city) 
            print(self.state)

class C (A, B):
    def __init__(self,Name, Age, city, state):
        A.__init__(self, Name, Age)
        B.__init__(self, city, state)

    def show3(self):
        self.show1()
        self.show2()    

A1=A("Gagan",22)
B1=B("jhansi","up")
C1=C("Rahul", 22, "kanpur", "up")

A1.show1()
B1.show2()
C1.show3()

# Multilevel Inheritance....

class A:
    def __init__(self,Name):
        self.Name=Name
    def show1(self):
        print(self.Name)

class B(A):
    def __init__(self,Name,Age):
        A.__init__(self,Name)
        self.Age = Age
    def show2(self):
        self.show1()
        print(self.Age) 

class C(B):
    def __init__(self, Name, Age, city):
        B.__init__(self,Name, Age)   
        self.city=city

    def show3(self):
        self.show2()
        print(self.city)

A1=C("gagan",22,"jhansi")
A1.show3()

# Hierarchical Inheritance
class A:
    def __init__(self,Name):
        self.Name=Name
    def show1(self):
        print(self.Name)

class B(A):
    def __init__(self,Name,Age):
        super().__init__(Name)
        self.Age = Age
    def show2(self):
        self.show1()
        print(self.Age) 

class C(A):
    def __init__(self, Name, city):
        super().__init__(Name)   
        self.city=city

    def show3(self):
        self.show1()
        print(self.city)

A1 = A("Gagan")
B1 = B("Rahul", 22)
C1 = C("Gagan", "Jhansi")

print("Class A")
A1.show1()

print("\nClass B:")
B1.show2()

print("\nClass C:")
C1.show3()


# Hybrid Inheritance

class A:
    def __init__(self, Name, **kwargs):
        super().__init__(**kwargs)
        self.Name = Name

    def show1(self):
        print("Name:", self.Name)


class B(A):
    def __init__(self, Age, **kwargs):
        super().__init__(**kwargs)
        self.Age = Age

    def show2(self):
        print("Age:", self.Age)


class C(A):
    def __init__(self, city, **kwargs):
        super().__init__(**kwargs)
        self.city = city

    def show3(self):
        print("City:", self.city)


class D(B, C):
    def __init__(self, Name, Age, city):
        super().__init__(
            Age=Age,
            city=city,
            Name=Name
        )

    def show4(self):
        self.show1()
        self.show2()
        self.show3()
        print("I am Hybrid Inheritance")


D1 = D("Gagan", 22, "Jhansi")

D1.show4()
