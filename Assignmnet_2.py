# tax pay depend on salary

# def taxpay(salary):
#     pay=1
#     if salary<30000:
#         print("tax you pay :",(salary*5)/100)
#     elif salary>30000 & salary<70000 :
#         print("tax you pay :",(salary*15)/100)
#     else:
#         print("tax you pay :",(salary*25)/100)

# sal=int(input("enter your slaary\n"))
# taxpay(sal)

# write a fun that take two input a, b and print all even number bt them

def printEven(a,b):
    for i in range(a,b):
        if(i%2==0):
            print(i)

a=int(input("enter value of a \n"))
b=int(input("enter value of b \n"))
printEven(a,b)

