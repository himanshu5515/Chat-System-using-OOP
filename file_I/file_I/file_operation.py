# - ------> Read file (sample.txt)

# f=open("E:\Prime\Python\sample.txt","r") # file object return ho ga
# # data=f.read()
# data=f.readline()
# print(data)

# data=f.readline()
# print(data)

# f.close()


# --> write in file

# f=open("E:\Prime\Python\sample.txt","w")
# f.write("text to overwrite \n the complete data")
# f.close()

# ------> Modes  <-------

# -->>(a)

# f=open("E:\Prime\Python\sample.txt","a")
# f.write("this is new append modes")

# f.close()

#-->>(x)

# f=open("sample2","x")
# f.write("this is new file")

# f.close()

#--->>(+)
f=open("E:\Prime\sample2","a+")
f.write(" bye")

print(f.read())


