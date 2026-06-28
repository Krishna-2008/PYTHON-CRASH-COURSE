class dog : 
    def __init__(self,name,age):
        self.name = name
        self.age = age
    
    def sit(self):
        print(f"{self.name} is now sitting.")
    
    def roll(self):
        print(f"{self.name} is now rolling.")
    
my_dog=dog("krishna",18)
print(f"my dog name is {my_dog.name}")
print(f"my dog age is {my_dog.age}")
my_dog.sit()
my_dog.roll()
your_dog=dog("paggal",99)
print(f"your dog name is {your_dog.name}")
print(f"your dog age is {your_dog.age}")
your_dog.sit()
your_dog.roll()