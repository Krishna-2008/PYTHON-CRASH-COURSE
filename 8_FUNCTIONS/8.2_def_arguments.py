# if we want to greet someone with there name 
def greeting (username):
    print(f"namaste,{username}")

greeting("krishna")


# Taking multiple argument
def pets(pet="dog",name="bablu"): # here we asing default value if we not input sam or somethin than default value prints
    print(f"your pet is {pet}")
    print(f"your pet name is {name}")
pets("cat","biluu")
pets("tiger")
pets()
