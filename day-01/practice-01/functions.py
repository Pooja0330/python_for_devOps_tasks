#Functions= kaam
#ek kam kro 2 number input lo or sum kara do
def sum_of_num():
    num1= int(input("enter number 1: "))
    num2= int(input("enter number 2: "))
    sum= num1+num2
print(sum)

#apply condition
env=input("enter the environment")
print(env)
if env=="stg":
    print("recheck the code")
elif env=="dev":
    print("coding is done")
else:
    print("don't deploy, it's critical")


