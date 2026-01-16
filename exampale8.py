"""

Encapsulation: Provide data hiding

   thare 3 visibility mode in python

   1)public:which is indepedently access from outside the class
   2)private:this is access inside the own class only
             private which is indicate by __(double underscore in prefix)
    
   3)protected: this is access by own class and child class.
              this is indicate by __(single underscore in prefix)

"""    
class product:
    def __init__(self):
        self.mobile=15000 # public memmber
        self.laptop=25000 #private member


    def display(self):
        print(self.mobile)
        print(self.laptop)

    def changeprice(self,new_price):
        self.laptop=new_price

obj=product()

#print(obj.mobile)
#print(obj.laptop) # it thrown an exception becouse its private data memmber

obj.display()

obj.changeprice(45000000)
obj.display()
