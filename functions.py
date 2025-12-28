# # block of code 
# def hello():
#     print("hello bachoo")

# hello()

# def name(*a):
#     print(a)
# name("himanshu", "ishu")

# def sum(a,b):
#     s=a+b
#     return s

# print(sum(2,3))

# def average(a,b,c):
#     print((a+b+c)/3)

# average(2,3,1)

# default parameter  created 
# def sum(non default parameter ..., default parameter)
# def sum(a,b=1):
#     print(a+b)

# sum(2,3) #5
# sum(2) #3cls

# find factorial of n

def factorial(num):
    fact=1
    for i in range(1,num+1):
        fact*=i
    return fact

num=int(input("Enter a number\n"))
print(factorial(num))
