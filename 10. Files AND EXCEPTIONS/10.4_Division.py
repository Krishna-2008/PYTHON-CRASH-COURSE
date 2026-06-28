print("Give me two number and i will divide them")
print("Press 'q' for quite")

while True:
    first_num = input("Enter 1st number : ")
    first_num=first_num.title()
    if first_num == "Q" :
        break
    sec_num = input("Enter 2nd number : ")
    sec_num=sec_num.title()
    if sec_num == "Q" :
        break

    try:
        answer = int(first_num)/int(sec_num)
    except ZeroDivisionError:
        print("you cant divide by zero")
    else :
        print(answer)