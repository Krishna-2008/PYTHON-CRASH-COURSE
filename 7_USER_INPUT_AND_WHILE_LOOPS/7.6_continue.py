""" Suppose we wnat to elmenate even num so we can use modulo opreater
 but what if we want to elmenat only one and randum value so here the 
 concept of continue comes which skip that value """
# odd num only
num = int(input("enter range : "))
for odd in range(num):
    if odd % 2 == 0 :
        continue
    else :
        print(odd)
print("code ended")
