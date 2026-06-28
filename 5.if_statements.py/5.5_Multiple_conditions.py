# What hapens if multiple condition is correct therefor we use only if statement and 
# else at lost if statement becuse in if-elif-else if one condition satisfied then the
# statement ended that means no other codition are able to check
# Here in this code we check that requested item is in menu (list) or not
menu = ["idli","sambhar","dosa","chatni","poha","samosa"]
if "idli" in menu : 
    print("Graet choce, we are preparing your order")
if "sambhar" in menu : 
    print("Graet choce, we are preparing your order")
if "dosa" in menu : 
    print("Graet choce, we are preparing your order")
if "chatni" in menu : 
    print("Graet choce, we are preparing your order")
if "poha" in menu : 
    print("Graet choce, we are preparing your order")
if "kuch bhi" in menu : 
    print("Graet choce, we are preparing your order")
else :
    print("Sorry,sir we dont have that item")

# Here for makin our code good looking we can also print something at last
print("Thank You")