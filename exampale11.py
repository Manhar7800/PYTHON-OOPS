""""
Student
   name
   subject
   city
   state
   pincode

   
emp

  name
  subject
  city
  state
  pincode
  
=================================

Address:

  city
  state
  pincode



        
                Student       emp
                name           name 
                subject        subject
                address         address

        """

class Address:
    def __init__(self,city,state,pincode):
        self.city=city
        self.state=state
        self.pincode=pincode


class student:
    def __init__(self,name,subject,address):
        self.name=name
        self.subject=subject
        self.address=address

    def display(self):
        print(f"name :{self.name}")
        print(f"city:{self.address.city}")


a1=Address("Ahembabad","guj",380015)
s1=student("Arav","python",a1)


s1.display()