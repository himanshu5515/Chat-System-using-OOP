#--> Many-from
#--> Operator overloading

# 1->Function overriding (involve inheritance)

class Employee:
    def get_designation(self):
        print("designation = Employeee")

class Teacher(Employee):
    def get_designation(self):
        print("designation = Teacher")

t1=Teacher()
t1.get_designation()


# 1-> Duck typing

class Employee():
    def get_designation(self):
        print("designation = Employeee")

class Teacher():
    def get_designation(self):
        print("designation = Teacher")

t1=Teacher()
t1.get_designation()

emp=Employee()
emp.get_designation()


# duck typing example-2

class Dog:
    def speak(self):
        print("Bark")

class Cat:
    def speak(self):
        print("Meow")

class Robot:
    def speak(self):
        print("Beep Boop")


def make_it_speak(entity):  #entity represents any object that is passed to the function.
    entity.speak()   # doesn't care about type


d = Dog()
c = Cat()
r = Robot()

for e in [d, c, r]:
    make_it_speak(e)



