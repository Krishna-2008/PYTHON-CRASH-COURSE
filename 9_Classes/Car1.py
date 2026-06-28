# Here we store multiple classes and import it in other file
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

class battery:
    def __init__(self,battery_size=40):
        self.battery_size=battery_size

    def describe_battery(self):
        print(f"This car has battery of {self.battery_size} kwh")

class Electric_car(car):
    def __init__(self, make, model, year):
        super().__init__(make, model, year)
        self.battery = battery()