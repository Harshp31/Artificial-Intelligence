#Import the fastapi class from the FastAPI Package 
from fastapi import FastAPI, Header



#Create an FastAPI application 
app = FastAPI(title="Backend API")

#First API Endpoint 
@app.get("/")
def home():
    return {"message": "Welcome"}

#Second API Endpoint
@app.get("/health")
def health_check():
    return {"Status": "Healthy"}

#Third API Endpoint
@app.get("/about")
def about():
    return {
        "application": "Backend API",
        "framework" : "FastAPI",
        "version": "1.0"
    }

#Fourth API Endpoint
@app.get("/contact")
def contact():
    return {
        "Phone no.": "7248xxxxx"
    }
    
#Fifth API Endpoint
@app.get("/users")
def user():
    return {
        "username": "harsh"
    }


#Path Parameters 
@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id}

#Query Parameters
@app.get("/products")
def get_products(category: str = None, price: float = None, limit: int = 10):
    return {
        "category": category,
        "price": price,
        "limit": limit
    }
    
#Request Headers
@app.get("/client-info")
def get_client_info(user_agent: str | None = Header(default = None)): 
    return{
        "user_agent": user_agent
    }

#Request Body using pydantic model
from pydantic import BaseModel, EmailStr
class User(BaseModel):
    name: str
    email: EmailStr
    age: int

@app.post("/users")
def create_user(user: User):
    return {
        "name": user.name,
        "email": user.email,
        "age": user.age
    }

print(User.schema_json(indent=2))  # Print the JSON schema of the User model

#Return Custorm HTTP Status Codes
from fastapi import status
@app.post("/users", status_code=status.HTTP_201_CREATED)
def create_user(user: User):
    return {
        "name": user.name,
        "email": user.email,
        "age": user.age
    }
    

#Handle Errors usning HTTPEception
from fastapi import HTTPException

users = {
    1: {"name": 'Harsh', 'email': "harsh@example.com"},
    2: {"name": 'John', 'email': "john@example.com"}
}

@app.get("/users/{user_id}")
def get_user(user_id: int):
    if user_id not in users:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    return users[user_id]

    
#HTTP Methods: GET, POST, PUT, DELETE, PATCH, OPTIONS, HEAD
