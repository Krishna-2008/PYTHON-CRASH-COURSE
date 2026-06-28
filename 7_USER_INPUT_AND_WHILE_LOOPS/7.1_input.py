# In this code we learn how user give there input 
message = input("Tell me something, and i will repeat it back to you : ") # This line takes input from user
print(message)

#  If you want to snet user an mesage but mesage is quite long so
prompt = "here i am going to print a long message for you so you can understand deeply"
prompt += "please tell me something so i can repeat it like a parrot or litile boy : "
message = input(prompt)
print(message)

# you can also print that prompt in two or several lines
prompt = "here i am going to print a long message for you so you can understand deeply"
prompt += "\nplease tell me something so i can repeat it like a parrot or litile boy : "
message = input(prompt)
print(message)

""" But as we take input prom user whats the class of input ? did you think that well the ans is sting 
but what if we want to take an integer or float so there is another function name int and float """
num_1 = int(input("tell me a num : "))
num_2 = int(input("tell me another num : "))
print(num_1+num_2)

# We use all we learn with input but i know it so i writre few  codes