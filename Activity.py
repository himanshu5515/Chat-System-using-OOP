# In this activity we have to find one specific word and their line number also

data=True
line=1
word="python"
with open(r"E:\Prime\Python\sample.txt","r") as f:
    while data :
       read=f.readline() 
       if(word in read):
           print(f"{word} found at line {line}")
           break
       line+=1
       print(read)
    
    
