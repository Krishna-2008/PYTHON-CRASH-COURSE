responces = {}
poll = True
while poll:
    name = input("Enter your name : " )
    responce = input("enter your responce : ")
    responces[name] = responce

    repeat = input("did you want to repeat if no plise type No :")
    repeat = repeat.title()
    if repeat == "No":
        poll = False
print(responces)