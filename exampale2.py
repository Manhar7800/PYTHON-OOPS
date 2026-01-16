"""

in python
self keyword:other programing it is similar like this keyword
self keyword which is refer current class properties 
this is indicate current class method and variables.

constructor: in python there is no such keyword like constructor
            insted of construcusetor we can use here __init__method

  this is behave like same like constructor

  #__init__ usko calll nhi karna padta automataclly 

"""

#class creat
class Student():
    def input(self,name,subject):
        self.name=name
        self.subject=subject

    def display(self):
        print(f"Enter your namr:{self.name} and subject is:{self.subject}")

#object creat
obj=Student()
obj.input("Manhar","Python")

obj.display()   