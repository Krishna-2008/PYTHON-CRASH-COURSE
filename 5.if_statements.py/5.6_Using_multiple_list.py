toppings = ["sev","tamatar","pyaz",'lasun',"adrak","mirchi"]
order_toppings = ["sev","tamatar","alu"]
for order_topping in order_toppings :
    if order_topping in toppings :
        print(f"We are adding your topping : {order_topping}")
    else :
        print(f"Sorry we dond have that topping : {order_topping}")
print("your order is finished")