class parrot:
    def  __init__(self,name,age):
        self.name=name
        self.age=age
        
    def sing(self,song):
        return"{} sings{}".format(self.name,song)
    def dance(self):
        return"{} is now dancing".format(self.name)
S=parrot()
print(S.sing("Sad"))
print(S.dance())
