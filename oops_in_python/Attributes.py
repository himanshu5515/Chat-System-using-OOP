class Student:
    college_name="GLA"  #class attributes

    def __init__(self,name,cgpa):
        self.name=name  
        self.cgpa=cgpa   #instance
        

    def show(self):
        print(self.college_name,self.name,self.cgpa)

stu1=Student("ishu",9.1)
stu2=Student("himashu",7.02)

print(Student.college_name)
print(stu1.name)
stu1.show()
stu2.show()