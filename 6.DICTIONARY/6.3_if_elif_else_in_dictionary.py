allen = {
    "colour" : "green",
    "point" : 5,
    'x_position': 200.0,
    'Y_position': 150.0,
    "speed" : "medium"
}
if allen["speed"] == "slow":
    allen["x_position"]=allen["x_position"]+5
    allen["Y_position"]=allen["Y_position"]+5
    print(allen["x_position"],allen["Y_position"])
elif allen["speed"] == "medium":
    allen["x_position"]=allen["x_position"]+10
    allen["Y_position"]=allen["Y_position"]+10
    print(allen["x_position"],allen["Y_position"])
elif allen["speed"] == "fast":
    allen["x_position"]=allen["x_position"]+5
    allen["Y_position"]=allen["Y_position"]+5
    print(allen["x_position"],allen["Y_position"])
else :
    print("there is something eror in game")
    print(allen["x_position"],allen["Y_position"])