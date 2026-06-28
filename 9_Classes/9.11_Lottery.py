from random import choice
lottery = [1,2,3,4,5,6,7,8,9,10,"a","b","c","d","e"]
for l in range (4):
    print(choice(lottery))
print ("any person matches this 4 num or lettor are the winner")
# in this code there is an problem what if same num comes twice or more time

# for that issu we have another function in that module 
from random import sample
lottery = [1,2,3,4,5,6,7,8,9,10,"a","b","c","d","e"]
print(sample(lottery,4)) # Here 4 indicates trhat you have to give only 4 value out of entire list
print ("any person matches this 4 num or lettor are the winner")
# Here as we see we did not required for loop also

# Probability of wining ticket
from random import sample
lottery = [1,2,3,4,5,6,7,8,9,10,"a","b","c","d","e"]
my_ticket = [1,2,"a","b"]
count = 0
while True:
    current_ticket = sample(lottery,4)
    count += 1

    if current_ticket == my_ticket :
        break
print(count)