class Restaurant:
    def __init__(self,r_name,c_name):
        self.r_name = r_name
        self.c_name = c_name

    def discribe_restaurant(self):
        print(f"Restaurant name is : {self.r_name}")
        print(f"Restaurant cuisine is : {self.c_name}")
    
    def open_restaurant(self):
        print("The restaurent is open")

krishna = Restaurant("KRISHNA","INDIAN")
krishna.discribe_restaurant()
krishna.open_restaurant()