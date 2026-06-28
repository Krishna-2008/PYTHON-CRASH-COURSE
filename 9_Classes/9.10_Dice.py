from random import randint
class Die :
    def __init__(self,sides = 6):
        self.sides = sides
    
    def roll(self):
        print(f"you got no : {randint(1,self.sides)} on die")

D6 = Die(6)
for i in range(10):
    D6.roll()

D6 = Die(10)
for i in range(10):
    D6.roll()

D6 = Die(20)
for i in range(10):
    D6.roll()