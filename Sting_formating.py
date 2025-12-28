a=5
b=10
sum=a+b

# Normal formating
print("sum is {}".format(sum))
print("language is {}".format("python"))
print("sum of {} & {} is {}".format(a,b,sum))

# index base formatting 
print("sum of {1} & {0} is {2}".format(a,b,sum))

# value base formatting
print("value of varible {a} & {b}".format(a=50,b=100))

#-------------------> F-string  <-----------------

c=14
d=15
print(f"sum of {a} & {b} is {a+b}")



