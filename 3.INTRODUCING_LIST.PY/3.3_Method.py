# Modifing or reasing the value in list
names = ["Krishna","Isha","Adarsh","Sheetal","Khusboo"]
names[-2] = "gattu"
print(names)

# Adding element at the end of the list
names.append("Kartik")
print(names)

# adding elemet at any position in list
names.insert(1,"kashish") # By doing that all elementr index number change according to 
# condition
print(names)

# Removing element from spaccific index
del names[0]
print(names)

# Removing element from last index
names.pop()
print(names)

# Removing an element by its value
names.remove("kashish")
print(names)

# Sorting a list
names.sort() # It sort in alphabatic order
print(names)

names = ["Krishna","Isha","Adarsh","aman","chaman","Sheetal","Khusboo"]
names.sort() # It sort in alphabatic order but lowercase come last also in that order
print(names)

names.sort(reverse=True) # It sort in reverse alphabatic order
print(names)


print(sorted(names)) # It sort it for only that line
print(names) # After it become as before as it

names = ["Krishna","Isha","Adarsh","aman","chaman","Sheetal","Khusboo"]
print(sorted(names,reverse=True)) # It sort it in reverse form for only that line
print(names) # After it become as before as it

# Reverse the hole list
names.reverse()
print(names)

# Len of list
print(len(names))
