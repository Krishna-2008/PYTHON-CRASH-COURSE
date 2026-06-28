# Sliceing
names = ["Krishna","Isha","Adarsh","Sheetal"]
print(names[1:3])

# If we didi not give first argument it start from 0
names = ["Krishna","Isha","Adarsh","Sheetal"]
print(names[:3])

# If we didi not give last argument it ends at -1
names = ["Krishna","Isha","Adarsh","Sheetal"]
print(names[1:])

# Negative sliceing work same

# Looping through slice
names = ["Krishna","Isha","Adarsh","Sheetal"]
for name in names[:3]:
    print(name)