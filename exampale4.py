class student:
    def __init__(self,name,subject,score):
        self.name=name
        self.subject=subject
        self.score=score

    def display(self):
        print(f"name={self.name}")
        print(f"subject={self.subject}")
        print(f"score={self.score}")


name=input("Enter name:")
subject=input("Enter subject:")
score=int(input("enter the score:"))

obj=student(name,subject,score)

obj.display()