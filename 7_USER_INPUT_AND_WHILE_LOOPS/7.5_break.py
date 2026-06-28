# bresk
""" Suppose we are going to crate a game so in a game thaere are many reasion
 for quoiting a game  assume that we have an allen game so in game if we won 
 the game is ended if we loose the game is ended if we quite the game is ended
 and much reasons lite that so for thiws we assume there is a flag which is of
 green colour that means all ok but if the flag colour changes the gme would 
 stop """
flag = True
while flag:
    message = input("Enter the message : ")
    if message != "quite":
        print(message)
        print("enter quite for end the program")
    else :
        print('code ended') 
        break 