#  Given a list of tuples with info(name, subject)
#      >list all unique course
#      > list students enrolled in english
#      > create dictionary(student, setof course)

list=[("ishu","maths"),("anjali","bio"),
      ("aman","english"),("yogendra","english"),
      ("aditya","computer"),("anushka","maths"),
      ("ishu","computer")]

# #course_set = set()

# for tup in list:
#    #print(tup[1])# value -> subject
#   # course_set.add(tup[1])

# print(course_set)
# # question 2 solved
# for name, course in list:
#    if(course=="english"):
#       print(name)


 # ques 3 solved
# dict={}

# for name,subject in list:
#    if(dict.get(name)==None):
#       dict.update({name:set()})  #
#       dict[name].add(subject)
#    else:
#       dict[name].add(subject)

# print(dict)
# output -->> {'ishu': {'maths', 'computer'}, 'anjali': {'bio'}, 'aman': {'english'}, 'yogendra': {'english'}, 'aditya': {'computer'}, 'anushka': {'maths'}}

# question 1. check palindrom

# str=input("enter a string\n")

# reve=str[::-1]

# if(str==reve):
#    print("yes")
# else:
#    print("No")

# ques 2--> find average of all number in list

# li=[1,2,3,4,5]
# len=len(li)
# sum=0

# for num in li:
#     sum+=num

# print(sum/len)

# ques 3--> nput two lists of integers from the user.Merge them into one list and sort the result

# a=5
# b=3
# list1=[]
# list2=[]

# for i in range(a):
#     num=int(input("enter a num \n"))
#     list1.append(num)

# for i in range(b):
#     numb=int(input("Enter a num\n"))
#     list2.append(numb)

# print(list1)
# print(list2)

# # merge
# for i in list2:
#     list1.append(i)

# list1.sort()

# print(list1)


# ques4--> 
tup=(1,2,3,4,5,6)
eventup=[]
oddtup=[]

for i in tup:
    if(i%2==0):
        eventup.append(i)
    else:
        oddtup.append(i)   


tup1=tuple(eventup)
tup2=tuple(oddtup)


print("original tuple: ",tup)
print("even tuple: ",tup1)
print("odd tuple :",tup2) 

