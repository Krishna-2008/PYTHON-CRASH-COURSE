# What hapens if we  doesnot know that how many input are pass by user ? 
# here come the concept of * airstrik means tuple
def m_pizza (size="medium",*toppings):
    print(f"We are making pizza of size :{size}with the following toppings")
    for topping in toppings :
        print(topping)
m_pizza("small","paratha","alu","tamatar")