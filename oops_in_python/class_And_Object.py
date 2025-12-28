class Student:
    
    # this is default constructor
    def __init__(self):
        print("default constructor is called")

    # parameter construor
    def __init__(self,name,cgpa):
        self.name=name
        self.cgpa=cgpa
    
   

    def show_cgpa(self):
        return self.cgpa
       

 
stu1=Student("ishu",6.99)
stu2=Student("himanshu",7.02)
print(stu1.show_cgpa())
print(f"student name is: {stu1.name} and its cgpa is : {stu1.show_cgpa()}")
print("syudent name is-> {}".format(stu1.name))



