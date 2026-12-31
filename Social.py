# sales = [12, 8, 15, 10, 20, 5]
# print(sales)
# print(sales[0])
# print(sales[-1])
# print(len(sales))
# sales[2] = 18
# print(sales)
# sales.append(14)
# print( sales)
# total = 0
# for quantity in sales:
#     total += quantity
# average = total / len(sales)
# print(total)
# print(average)


# r = [28, 29, -999, 31, -999, 30]
# print(r.count(-999))
# c = []
# for x in r:
#     if x != -999:
#         c.append(x)
# print(c)
# print(len(c))
# print(max(c))
# print(min(c))
# print(r)


# r = [28, 29, -999, 31, -999, 30]
# print(r.count(-999))
# c = []
# for x in r:
#     if x != -999:
#         c.append(x)

# print(c)
# print(len(c))
# print(max(c))
# print(min(c))
# print(r)

# with open("content.txt", "r") as f:
#     f.read("Hello World")

# with open("content.txt", "r+") as f:
#     print(f.read())
#     print(f.readlines())
# import csv 
# data = [    ["Name", "Age", "Mark"],    ["Santhiya", 32, 90],    ["Joshitha", 5, 95],    ["Kumar", 25, 85] ]
# with open("students.csv", "w", newline="\n") as file:   
#      writer = csv.writer(file)   
#      writer.writerows(data)

# import csv 
# with open("students.csv", "r", newline="") as file:    
#     reader = csv.reader(file)    
#     for row in reader:        
#         print(row,end=" ")

# import csv
# # with open("students.csv", "r", newline="") as file:
# #     reader = csv.DictReader(file)
# #     for row in reader:
# #         print(row["Name"])

# import json 
# student = {    "name": "Santhiya",    "age": 32,    "mark": 90,    "skills": ["Python", "AWS", "Docker"] }
# with open("D:\\50Arrays\\filehandle\\file.json", "w") as file:    
#     json.dump(student, file, indent=3)

# import json

# with open("filehandle/file.json", "r") as file:
# 	data = json.load(file)

# print(data["name"])
# print(data["skills"])







# class ClassName:
#     def display(self):
#         print("Hello")

# obj = ClassName()
# obj.display()


# class ClassName:
#     def display(self):
#         print("Hello")

# obj = ClassName()
# obj.display()


# class Employee:
#     def display(self, emp_id, name):
#         print("Employee ID:", emp_id)
#         print("Employee Name:", name)


# e1 = Employee()
# e1.display(101, "Kumar")

# class Car:
#     def display(self, brand, colour):
#         print("Brand:", brand)
#         print("Colour:", colour)


# c1 = Car()
# c2 = Car()
# c3 = Car()

# c1.display("BMW", "Black")
# c2.display("Audi", "White")
# c3.display("Tesla", "Red")

# class Mobile:
#     def display(self, name, price):
#         print("Mobile Name:", name)
#         print("Mobile Price:", price)


# m1 = Mobile()
# m1.display("iPhone 17", 80000)


# class Book:
#     def display(self, book_name, author):
#         print("Book Name:", book_name)
#         print("Author:", author)


# b1 = Book()
# b1.display("Wings of Fire", "APJ Abdul Kalam")


# class Laptop:
#     def display(self, brand, ram):
#         print("Laptop Brand:", brand)
#         print("RAM:", ram)


# l1 = Laptop()
# l1.display("Dell", "16GB")


# class BankAccount:
#     def display(self, name, balance):
#         print("Account Holder:", name)
#         print("Balance:", balance)


# a1 = BankAccount()
# a1.display("Ramesh", 50000)


# class Product:
#     def display(self, name, price):
#         print("Product Name:", name)
#         print("Product Price:", price)


# p1 = Product()
# p2 = Product()

# p1.display("Laptop", 55000)
# p2.display("Mobile", 25000)

# class Employee:
#     def __init__(self, emp_id, name, salary):
#         self.emp_id = emp_id
#         self.name = name
#         self.salary = salary

#     def display(self):
#         print("Employee ID:", self.emp_id)
#         print("Employee Name:", self.name)
#         print("Salary:", self.salary)


# e1 = Employee(101, "Arun", 35000)
# e1.display()

# class BankAccount:
#     def __init__(self, name, balance):
#         self.name = name
#         self.balance = balance

#     def deposit(self, amount):
#         self.balance = self.balance + amount
#         print("Amount Deposited:", amount)

#     def check_balance(self):
#         print("Account Holder:", self.name)
#         print("Current Balance:", self.balance)


# a1 = BankAccount("Ravi", 10000)

# a1.check_balance()

# a1.deposit(5000)

# a1.check_balance()


# class Calculator:
#     def __init__(self, a, b):
#         self.a = a
#         self.b = b

#     def addition(self):
#         print("Addition:", self.a + self.b)

#     def subtraction(self):
#         print("Subtraction:", self.a - self.b)

#     def multiplication(self):
#         print("Multiplication:", self.a * self.b)

#     def division(self):
#         if self.b != 0:
#             print("Division:", self.a / self.b)
#         else:
#             print("Cannot divide by zero")


# c1 = Calculator(20, 10)

# c1.addition()
# c1.subtraction()
# c1.multiplication()
# c1.division()


# class Parent:
#     def display(self):
#         print("Parent class")


# class Child(Parent):
#     pass


# obj = Child()
# obj.display()

# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age


# class Student(Person):
#     def __init__(self, name, age, student_id):
#         super().__init__(name, age)
#         self.student_id = student_id

#     def display(self):
#         print("Name:", self.name)
#         print("Age:", self.age)
#         print("Student ID:", self.student_id)


# s1 = Student("Ragavan", 21, 101)
# s1.display()


# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary


# class Manager(Employee):
#     def __init__(self, name, salary, department):
#         super().__init__(name, salary)
#         self.department = department

#     def display(self):
#         print("Employee Name:", self.name)
#         print("Salary:", self.salary)
#         print("Department:", self.department)


# m1 = Manager("Arun", 60000, "Cyber Security")
# m1.display()


# class BankAccount:
#     def __init__(self, name, balance):
#         self.name = name
#         self.balance = balance

#     def display(self):
#         print("Account Holder:", self.name)
#         print("Balance:", self.balance)


# class SavingsAccount(BankAccount):
#     def __init__(self, name, balance, interest_rate):
#         super().__init__(name, balance)
#         self.interest_rate = interest_rate

#     def calculate_interest(self):
#         interest = self.balance * self.interest_rate / 100
#         print("Interest:", interest)


# s1 = SavingsAccount("Ravi", 50000, 5)

# s1.display()
# s1.calculate_interest()