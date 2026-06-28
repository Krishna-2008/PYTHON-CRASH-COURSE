def list(un_varified=[],varified=[]):

    while un_varified:
        current = un_varified.pop()
        varified.append(current)
        print(f"unverified : {un_varified}")
        print(f"verified : {varified}")
print("ALL USER VERIFIED")

un_varified = ["krishna","isha","pranay"]
verified = []
list(un_varified,verified)