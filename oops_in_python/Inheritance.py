class Employee:
    start_time="10am-"
    End_time="-6pm"

    def changetime(self,newendtime):
        self.End_time=newendtime

class Teacher(Employee):
    def __init__(self,subject):
        self.subject=subject

class AdminStaff(Employee):
    def __init__(self,role):
        self.role=role

staff1=AdminStaff("your are software_Engineer in Accenture")
print(staff1.role,staff1.start_time,staff1.End_time)


t1=Teacher("Maths")
print(t1.start_time,t1.End_time,t1.subject)
t1.changetime("5pm")
print(t1.start_time,t1.End_time,t1.subject)


# --------->> Type of Inheritance

# ------------------------->>>       Multi level inheritance <<<<<<<<<--------------------


class Employee:
    starttime="10am"
    endtime="6pm"

class AdminStaff(Employee):
    def __init__(self,role):
        self.role=role

class Accountant(AdminStaff):
    def __init__(self,salary,role):
        super().__init__(role)
        self.salary=salary

Acc1=Accountant(20_000,"Intern")
print(Acc1.role,Acc1.salary,Acc1.starttime,Acc1.endtime)


#-------------------->>                multiple inheritance

class Teacher:
    def __init__(self,salary):
        self.salary=salary

class Student:
    def __init__(self,gpa):
        self.gpa=gpa

class TA(Teacher, Student):
    def __init__(self,salary,gpa,name):
        super().__init__(salary)
        Student.__init__(self,gpa)
        self.name=name

ta1=TA(15_000,6.99,"Himanshu")
print(ta1.name,ta1.salary,ta1.gpa)

