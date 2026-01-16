class student:
    def __init__(self,name,score):
        self.name=name
        self.score=score

    def setName(self,name):
        self.name=name

    def getName(self):
        return self.name
    
    def setscore(self,score):
        self.score=score

    def getscore(self):
        return self.score
    
obj=student("AAA",89)
print(obj.getName())

obj=student("BBB",77)
print(obj.getscore)


