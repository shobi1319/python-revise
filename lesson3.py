def add(num1,num2):
	return num1+num2
def mul(n1,n2):
        return n1*n2
def div(n1,n2):
        return n1/n2
def sub(n1,n2):
        return n1-n2
list=[]

list.append(add(3, 3))
list.append(mul(3, 3))
list.append(sub(3, 3))
list.append(div(3, 3))

for num in list:
	print(num)


dict = {"name": "Ali", "Class": "C", "Age": "20"}


print(dict.get("name"))
print(dict.values())
print(dict.keys())

students = {
    "s1": {"name": "Ali", "age": 20},
    "s2": {"name": "Ahmed", "age": 22}
}

def getStudent(name):
    for student in students.values():
        if student["name"] == name:
            return student
    return "Student not found"

print(getStudent("Ali"))



class Calculator:
    def __init__(self):
        pass  # nothing to initialize, but good habit to have it

    def add(self, num1, num2):
        return num1 + num2

    def mul(self, num1, num2):
        return num1 * num2

    def sub(self, num1, num2):
        return num1 - num2

    def div(self, num1, num2):
        if num2 == 0:
            return "Can't divide by zero"
        return num1 / num2


# Now CREATE the object and USE it
calc = Calculator()
print(calc.add(5, 3))   # 8
print(calc.mul(4, 2))   # 8
print(calc.div(10, 0))  # Can't divide by zero



class Vehicle:
	def __init__(self, brand, speed):
		self.brand=brand
		self.speed=speed
	def describe(self):
		print(f"{self.brand} is with speed is {self.speed}")



class Car(Vehicle):
	def describe(self):
		print(f"{self.brand} is a car with speed is {self.speed}")

class Bike(Vehicle):
	def describe(self):
		print(f"{self.brand} is a Bike with speed is {self.speed}")

c = Car("Toyota", 180)
b = Bike("Yamaha", 120)

c.describe() 
b.describe()

	

class Student2:
    def __init__(self, name, grade):
        self.name = name
        self.__grade = grade

    def set_grade(self, grade):
        if grade < 0 or grade > 100:
            print("Invalid grade")
        else:
            self.__grade = grade

    def get_grade(self):
        return self.__grade

    def get_remarks(self):
        if self.__grade >= 50:  # use self.__grade not just grade
            return "Pass"
        else:
            return "Fail"

s1 = Student2("Ali", 75)  # you wrote Student instead of Student2
print(s1.get_grade())
print(s1.get_remarks())
s1.set_grade(110)
s1.set_grade(45)
print(s1.get_remarks())