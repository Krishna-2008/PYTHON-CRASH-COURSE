# We are making list in dictionary
pizza = {
    "sizes" : ["small","medium","large"],
    "toppings" : ["tamatar","batla","chees","peri-peri","paner"],
    "crust" : "thick",
}
print(f"You order an pizza of size {pizza['sizes'][1]} with the following toppings")
for topping in pizza["toppings"] :
    print(topping)