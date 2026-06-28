"""" Here we write punction only and then we create another file which import function and use that function """
def m_pizza (size="medium",*toppings):
    print(f"We are making pizza of size :{size}with the following toppings")
    for topping in toppings :
        print(topping)