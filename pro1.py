
# class and object
"""
class Simpale:
    name="manhar"

s1=Simpale()
print(s1.name)
"""

#constructor method

"""class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age


s1=Student("manhar",89)
print(s1.name)
print(s1.age)"""



# Constructor method outomatic call kar deta he object ko

class Student:
    def __init__(self,name,address,score):
        self.name=name
        self.address=address
        self.score=score

    def Display(self):
        print(f"name is {self.name} and address is {self.address} and score is {self.score}")


s1=Student("manhar","Dhandhuka",9000)
s1.Display()

# Without constructor
# mainuly call karna padta he- 

class Student:
    def set_data(self,name,address,score):
        self.name=name
        self.address=address
        self.score=score

    def Display(self):
        print(f"name is {self.name} and {self.address} and {self.score}")

s2=Student()
s2.set_data("Manhar","Dhandhuka",8000)
s2.Display()


"""
class:
-class is userdifine data type,which is containe by similar and dis-similar 
-class is represant by class keyword

object:
-object is intance vriable of class
-using of object can be accses prority of variable of class
-object is blue print of class
"""

# Constructor use and data paftch user

class Simpale:
    def __init__(self,name,address,score):
        self.name=name
        self.address=address
        self.score=score

    def Display(self):
        print(f"name:{self.name} and address:{self.address} and score is:{self.score}")

name=input("Enter the name:")
address=input("Enter the address:")
score=int(input("Entre the score:"))

s1=Simpale(name,address,score)
s1.Display()


