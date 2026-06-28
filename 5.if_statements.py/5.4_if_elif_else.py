# Here we write code for amusement park ticket if person age is less or equal to 5 then 
# ticket is free or if persons age is greter than 5 or less than or equal to 25 then
# price is 5$ or if age is greter than 25 and less than or equal to 50 then price is 3$ 
# or if age is greter than 50 then price is 1$
age = 18
if age > 0 and age <= 5 :
    print("Your entry price is : 0$")
elif age  > 5 and age <=25 :
    print("Your entry price is : 5$")
elif age  > 25 and age <=50 :
    print("Your entry price is : 3$")
else :
    print("Your entry price is : 1$")
# Here we can see that we can use multiple elif block as much as required
# and we can also replace else block with elif that means we didi not required else much 