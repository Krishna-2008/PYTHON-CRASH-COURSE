# We can make as many as allen as much as we required
allens = []
for allen_num in range(30) :
    allen = {"colour" : "green","point" : "5","speed" : "slow"}
    allens.append(allen)

# Printing 5 allen
for allen in allens[:5]:
    print(allen)

# Showing how many allens are created
print(f"{len(allens)} allens are created")

# Suppose now we want to change colour,point and speed of 3 allen (upgrade)
for allen in allens[:3] :
    allen["colour"] = "yellow"
    allen["point"] = 10
    allen["speed"] = "medium"

# Now printing starting 5 allen
# Printing 5 allen
for allen in allens[:5]:
    print(allen)
