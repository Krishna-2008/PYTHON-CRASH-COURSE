# here if we write rong code we see tracebaks in output 
# to overcome this issue we have an function try
try:
    print(5/0)
except ZeroDivisionError:
    print("you cant divide by zero")
# if we ru n this code there is no error and the code works normaly
# even it doesnt stop