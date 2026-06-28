# we can add more key-value in dictionry
allen = {
    "colour" : "green",
    "point" : 5,
    "name" : None,
}
allen["x_position"] = 100.00
allen["Y_position"] = 150.00
print(allen)

# We can also create an empty dictionary
books = {}

# we can also modify kee
allen["x_position"] = 200.00
print(allen)

# We can also delete key-value pair 
del allen["point"]
print(allen)

# get method
allen = {
    "colour" : "green",
    "point" : 5,
}
print(allen["name"])
print(allen.get("name"))
# Here the questin comes  why we use get method ?
# We use get method when value is not define it doesnot show any error.