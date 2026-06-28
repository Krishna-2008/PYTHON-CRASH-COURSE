names = ["Krishna","Isha","Adarsh","Sheetal"]
namess = names[:]
names.append("kartik")
namess.append("kashish")
print(names)
print(namess)
# THis coping a list but after that both lists are individual

names = ["Krishna","Isha","Adarsh","Sheetal"]
namess = names
names.append("kartik")
namess.append("kashish")
print(names)
print(namess)
# They copy list at all time 
