from fastapi import FastAPI, Header, status, HTTPException
from pydantic import BaseModel, EmailStr

app = FastAPI(title="User Management API")

#Request Body structure 
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    age: int
    
    
#Temporary storage (not a real database)
users = {}
next_id = 1

#create a new user
@app.post("/users", status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate):
    global next_id
    
    for existing_user in users.values():
        if existing_user["email"] == user.email:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already exists."
            )
    
    users[next_id] = {
        "id": next_id,
        **user.model_dump()
    }
    
    created_user = users[next_id]
    next_id += 1
    
    return {
        "message": "User created successfully.",
        "user": created_user
    }
    
#Retrieve a specific user 
