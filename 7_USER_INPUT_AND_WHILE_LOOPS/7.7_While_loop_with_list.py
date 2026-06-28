""" Suppose we craete a website and there is unverified user and 
 we want to verify them """
un_varified = ["krishna","isha","pranay"]
verified = []
while un_varified:
    current = un_varified.pop()
    verified.append(current)
    print(f"unverified : {un_varified}")
    print(f"verified : {verified}")
print("ALL USER VERIFIED")