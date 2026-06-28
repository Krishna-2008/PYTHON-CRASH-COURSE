class car :
    def __init__(self,make,model,year):# Here we are passing arguments and init it default
        self.make = make
        self.model = model# Here we making them self means this value can change
        self.year = year
        self.odometer = 0 # we can also asing value

    def describe_car(self):
        print(f"my car company is {self.make}")
        print(f"my car model num is {self.model}")
        print(f"my car was made in year {self.year}")

    def read_odometer(self):
        print(f"This car has {self.odometer} miles on it.")

    def update_odometer(self,milage):
        if milage >= self.odometer:
            self.odometer=milage
            print(f"reading upgrade to {milage} miles.")
        else :
            print("you are rolling back that not possible.")

    def incriment_odometer(self,add):
        if add < 0:
            print("you are entering negative value which is not possible")
        else:
            self.odometer+=add
            print(f"reading wae upgraded to {self.odometer}")

my_car=car("honda",760,2700)              
my_car.describe_car()
my_car.read_odometer()
my_car.update_odometer(12)
my_car.incriment_odometer(12)