#abstraction

#Abstract mins prents method bana ke deta use kya karna vo child class marji he


from abc import ABC,abstractmethod

class parent(ABC):
    @abstractmethod
    def display():
        pass

class A(parent):
    def display(self):
        print("THis is A display")

class B(parent):
    def display(self):
        print("THis is B display")


a=A()
a.display()
b=B()
b.display()