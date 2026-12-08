# #Import the fastapi class from the FastAPI Package 
from fastapi import FastAPI, Header, HTTPException



# #Create an FastAPI application 
app = FastAPI(title="Backend API")

# #First API Endpoint 
# @app.get("/")
# def home():
#     return {"message": "Welcome"}

# #Second API Endpoint
# @app.get("/health")
# def health_check():
#     return {"Status": "Healthy"}

# #Third API Endpoint
# @app.get("/about")
# def about():
#     return {
#         "application": "Backend API",
#         "framework" : "FastAPI",
#         "version": "1.0"
#     }

# #Fourth API Endpoint
# @app.get("/contact")
# def contact():
#     return {
#         "Phone no.": "7248xxxxx"
#     }
    
# #Fifth API Endpoint
# @app.get("/users")
# def user():
#     return {
#         "username": "harsh"
#     }


# #Path Parameters 
# @app.get("/users/{user_id}")
# def get_user(user_id: int):
#     return {"user_id": user_id}

# #Query Parameters
# @app.get("/products")
# def get_products(category: str = None, price: float = None, limit: int = 10):
#     return {
#         "category": category,
#         "price": price,
#         "limit": limit
#     }
    
# #Request Headers
# @app.get("/client-info")
# def get_client_info(user_agent: str | None = Header(default = None)): 
#     return{
#         "user_agent": user_agent
#     }

# #Request Body using pydantic model
# from pydantic import BaseModel, EmailStr
# class User(BaseModel):
#     name: str
#     email: EmailStr
#     age: int

# @app.post("/users")
# def create_user(user: User):
#     return {
#         "name": user.name,
#         "email": user.email,
#         "age": user.age
#     }

# print(User.schema_json(indent=2))  # Print the JSON schema of the User model

# #Return Custorm HTTP Status Codes
# from fastapi import status
# @app.post("/users", status_code=status.HTTP_201_CREATED)
# def create_user(user: User):
#     return {
#         "name": user.name,
#         "email": user.email,
#         "age": user.age
#     }
    

# #Handle Errors usning HTTPEception
# from fastapi import HTTPException

# users = {
#     1: {"name": 'Harsh', 'email': "harsh@example.com"},
#     2: {"name": 'John', 'email': "john@example.com"}
# }

# @app.get("/users/{user_id}")
# def get_user(user_id: int):
#     if user_id not in users:
#         raise HTTPException(
#             status_code=404,
#             detail="User not found"
#         )
#     return users[user_id]


#---------------OOPS-----------------

#Class and Object 

# class Student:   #Creates a class 
#     def __init__(self, name, age): #It is a constructor-like intialization method, automatically called when object is created
#         self.name = name #Self refer to thr current object
#         self.age = age
    
#     def show_details(self):  #A methd, meaning a function defined inside a class
#         return {
#             "name": self.name,
#             "age": self.age
#         }
    
# student1 = Student("Harsh", 22)
# student2 = Student("Rahul", 21)

# print(student1.show_details())
# print(student2.show_details())


##Four Pillars of OOPS---- 
#1- Encapsulation(Hiding the private or messy stuff inside)


# class BankAccount:
#     def __init__(self, owner, bank, balance):
#         self.owner = owner
#         self._bank = bank
#         self.__balance = balance
        
#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount
#             print(f"Deposited {amount}, New Balance = {self.__balance}")
#         else:
#             print("Invalid Amount")
        
#     def withdrawl(self, amount):
#         if amount > self.__balance:
#             print("Insufficient balance!")
#         else:
#             self.__balance -= amount
#             print(f"withdrawn {amount}, Balance: {self.__balance}")
        
#     def get_balance(self):
#         return self.__balance

# acc = BankAccount("Harsh", "SBI", 5000)
# acc.deposit(2000)
# acc.withdrawl(1000)
# print(acc.get_balance())

##2-Inheritance:- It allows one class to reuse and extend another class's functionality

# class Employee:
    
#     def work(self):
#         print("Employee is working")
        
    
# class Manager(Employee):
     
#      def manage_team(self):
#          print("Manager is managing the team")
         
# manager = Manager()

# manager.work()
# manager.manage_team()

##3- Polymorphism:- Polymorphism means different classes can provide their own implementation of the same method(Achiened by method overriding and duck typing)
# class UPI:
#     def pay(self):
#         print("Payment throug UPI")
        
# class Card:
#     def pay(self):
#         print("Payment through card")
        
        
# def process_payment(payment_method):
#     payment_method.pay()

# process_payment(UPI())
# process_payment(Card())

##4- Abstraction:- Abstraction means essential functionality while hiding implementation details.
from abc import ABC, abstractmethod

# class Payment(ABC):
    
#     @abstractmethod
#     def pay(self, amount):
#         pass
    
# class UPI(Payment):
    
#     def pay(self, amount):
#         print(f"Paid {amount} through UPI")
        
# payment = UPI()
# payment.pay(500)

##xxxxxxxxxxxxx------------IN FASTAPI---------------xxxxxxxxxxxxxxxxxxxxxxxxx

# class StudentService:
#     def get_student(self, student_id):
#         return {
#             "id": student_id,
#             "name": "Harsh"
#         }
        
    
# student_service = StudentService()


# @app.get("/students/{student_id}")
# def get_students(student_id: int):
#     return student_service.get_student(student_id)


#Exception Handling: Using all four blocks 

# try:
#     number = int(input("Enter a number: "))
#     result = 100 / number

# except ZeroDivisionError:
#     print("Number Cannot be zero")

# except ValueError:
#     print("Please enter a valid integer")
    
# else:
#     print("Results: ", result)

# finally:
#     print("Operation Completed")

###Raising your own exeption 
# def withdraw(balance, amount):
#     if amount > balance:
#         raise ValueError("Insufficient balance")
    
#     return balance - amount

# print(withdraw(1000, 1500))

###Exception handling in FastAPI

# students = {
#     1: {"name": "Harsh"},
#     2: {"name": "Rahul"}
# }

# @app.get("/students/{student_id}")
# def get_student(student_id: int):
    
#     if student_id not in students:
#         raise HTTPException(
#             status_code=404,
#             detail="Student Not found"
#         )
        
#     return students[student_id]