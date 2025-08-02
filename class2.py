# Module 2: Object-Oriented Programming (OOP) in Python for AI: Master the principles of OOP (classes, objects,
# inheritance, 
# polymorphism,
# encapsulation) 
# and understand how to apply them effectively in AI development. 
# Learn to structure complex AI systems using object-oriented design for modularity and reusability.

class Student:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age
    def disply_info(self):
        print(f"Name: {self.name}, Age:{self.age}")

st=Student('John', 20)
st.disply_info()

class Teacher:
    def __init__(self, name: str, subject: str):
        self.name = name
        self.subject = subject
    def display_info(self):
        print(f"Name: {self.name}, Subject: {self.subject}")
t=Teacher('Alice', 'Mathematics')
t.display_info()    

class Course:
    def __init__(self, title: str, duration: int):
        self.title = title
        self.duration = duration
    def display_info(self):
        print(f"Title: {self.title}, Duration: {self.duration} weeks")  
c=Course('AI Fundamentals', 12)
c.display_info()

class School:
    def __init__(self, name: str):
        self.name = name
        self.students = []
        self.teachers = []
        self.courses = []

    def add_student(self, student: Student):
        self.students.append(student)

    def add_teacher(self, teacher: Teacher):
        self.teachers.append(teacher)

    def add_course(self, course: Course):
        self.courses.append(course)

    def display_info(self):
        print(f"School Name: {self.name}")
        print("Students:")
        for student in self.students:
            student.disply_info()
        print("Teachers:")
        for teacher in self.teachers:
            teacher.display_info()
        print("Courses:")
        for course in self.courses:
            course.display_info()
# Example usage
school = School("Tech Academy")
school.add_student(st)
school.add_teacher(t)
school.add_course(c)
school.display_info()

class BankAccount:
    def __init__(self, account_number: str, balance: float = 0.0):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount: float):
        if amount > 0:
            self.balance += amount
            print(f"Deposited {amount}. New balance is {self.balance}.")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount: float):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew {amount}. New balance is {self.balance}.")
        else:
            print("Withdrawal amount must be positive and less than or equal to the current balance.")

    def display_balance(self):
        print(f"Account Number: {self.account_number}, Balance: {self.balance}")
# Example usage
account = BankAccount("123456789")
account.deposit(1000)
account.withdraw(200)
account.display_balance()


    

