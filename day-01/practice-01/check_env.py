#Get the environment from user and print it.
env= input("Enter the environment: ")
print(env)

#conditional statement(simple else if)
#if env =="prod":
 #   print("don't deploye on friday")
#else:
 #   print("safe to deploy the code")

 #conditional statement 

if env== "prod":
    print("don't deploy on friday")
elif env=="staging":
    print("tae backup and test twice")
else:
    print("safe to deploy any day on weekdays")
 


a= int(input("enter num 1"))
b= int(input("enter num 2"))
#type casting- conversion of 1 data type to another
print("the multiplication is:", a*b)
print("the addition is:", a+b)
print("the subtraction is:", a-b)
print("the division is:", a/b)

