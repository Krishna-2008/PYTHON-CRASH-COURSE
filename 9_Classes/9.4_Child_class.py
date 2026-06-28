# class car :
#     def __init__(self,make,model,year):# Here we are passing arguments and init it default
#         self.make = make
#         self.model = model# Here we making them self means this value can change
#         self.year = year
#         self.odometer = 0 # we can also asing value

#     def describe_car(self):
#         print(f"my car company is {self.make}")
#         print(f"my car model num is {self.model}")
#         print(f"my car was made in year {self.year}")

#     def read_odometer(self):
#         print(f"This car has {self.odometer} miles on it.")

#     def update_odometer(self,milage):
#         if milage >= self.odometer:
#             self.odometer=milage
#             print(f"reading upgrade to {milage} miles.")
#         else :
#             print("you are rolling back that not possible.")

#     def incriment_odometer(self,add):
#         if add < 0:
#             print("you are entering negative value which is not possible")
#         else:
#             self.odometer+=add
#             print(f"reading wae upgraded to {self.odometer}")

# class Electric_car(car):
#     def __init__(self, make, model, year):
#         super().__init__(make, model, year)

# my_car = Electric_car("krishna",1,2060)
# my_car.describe_car()
# # Here we created a chid class which asses all object from perent classs



# # Now we are going to give new objects
# class car :
#     def __init__(self,make,model,year):# Here we are passing arguments and init it default
#         self.make = make
#         self.model = model# Here we making them self means this value can change
#         self.year = year
#         self.odometer = 0 # we can also asing value

#     def describe_car(self):
#         print(f"my car company is {self.make}")
#         print(f"my car model num is {self.model}")
#         print(f"my car was made in year {self.year}")

#     def read_odometer(self):
#         print(f"This car has {self.odometer} miles on it.")

#     def update_odometer(self,milage):
#         if milage >= self.odometer:
#             self.odometer=milage
#             print(f"reading upgrade to {milage} miles.")
#         else :
#             print("you are rolling back that not possible.")

#     def incriment_odometer(self,add):
#         if add < 0:
#             print("you are entering negative value which is not possible")
#         else:
#             self.odometer+=add
#             print(f"reading wae upgraded to {self.odometer}")

# class Electric_car(car):
#     def __init__(self, make, model, year):
#         super().__init__(make, model, year)
#         self.battery_size = 40

#     def describe_battery(self):
#         print(f"the car has batter of {self.battery_size} %")

# my_car = Electric_car("krishna",1,2060)
# my_car.describe_battery()


# # Suppose that something in parent class that we dont want to include in child class
# # Suppose for gas tank
# # so we overriding them
# class Electric_car(car):
#     def __init__(self, make, model, year):
#         super().__init__(make, model, year)
#         self.battery_size = 40

#     def describe_battery(self):
#         print(f"the car has batter of {self.battery_size} %")

#     def gass_tank(self):
#         print("this car have not gass tank.")

# my_car = Electric_car("krishna",1,2060)
# my_car.describe_battery()
# my_car.gass_tank()


# as we see we rime many in this class and we want to add more details but it seem too meshy
# so we can create another class which work together this is called composition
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

my_car = Electric_car("krishna",1,2060)
my_car.battery.describe_battery()

# Here we understand that if we want to create many class and want them to run together then we have to describe second class firstly