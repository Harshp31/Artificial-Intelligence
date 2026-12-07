from fastapi import FastAPI, Header, status, HTTPException, Query
from pydantic import BaseModel, EmailStr

app = FastAPI(title="User Management API")

#Request Body structure 
# class UserCreate(BaseModel):
#     name: str
#     email: EmailStr
#     age: int
    
    
# #Temporary storage (not a real database)
# users = {}
# next_id = 1

# #create a new user
# @app.post("/users", status_code=status.HTTP_201_CREATED)
# def create_user(user: UserCreate):
#     global next_id
    
#     for existing_user in users.values():
#         if existing_user["email"] == user.email:
#             raise HTTPException(
#                 status_code=status.HTTP_409_CONFLICT,
#                 detail="Email already exists."
#             )
    
#     users[next_id] = {
#         "id": next_id,
#         **user.model_dump()
#     }
    
#     created_user = users[next_id]
#     next_id += 1
    
#     return {
#         "message": "User created successfully.",
#         "user": created_user
#     }
    
# #Retrieve a specific user 
# @app.get("/users/{user_id}")
# def get_user(user_id: int):
#     if user_id not in users:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail="User not found."
#         )
    
#     return users[user_id]

# #Retrieve all users using pagination
# @app.get("/users")
# def get_all_users(
#     limit: int = Query(default=10, ge=1, le=100, description="Number of users to return"),
#     offset: int = Query(default=0, ge=0, description="Number of users to skip")):
    
#     all_users = list(users.values())
    
#     return {
#         "total": len(all_users),
#         "limit": limit,
#         "offset": offset,
#         "data": all_users[offset:offset + limit]
#     }
    


# #Check client Information
# @app.get("/client-info")
# def get_client_info(user_agent:str | None = Header(default=None)):
#     return {
#         "user_agent": user_agent
#     }


#STATEFUL IMPLEMENTATION
#We are creating a simple login system

#server-side session storage 

sessions = {}

@app.post("/login/{user_id}")
def login(user_id: int):
    
    #server remembers the user 
    sessions[user_id] = {
        "logged_in": True
    }
    
    return {"message": "Login Sucessful"}

@app.get("/profile/{user_id}")
def profile(user_id: int):
    
    #server checks its stored session
    if user_id not in sessions:
        return {"message": "Please login first"}
    
    return {
        "user_id": user_id,
        "message": "Welcome to your profile"
    }    
    
    
    
#STATELESS IMPLEMENTATION

valid_tokens = {
    "token_harsh_123":101,
    "token_rahul_456":102
}

@app.get("/profile")
def get_profile(authorization: str | None = Header(default=None)):
    if authorization is None:
        raise HTTPException(
            status_code=401,
            detail="Authorization token missing"
        )
        
    if not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=401,
            detail="Invalid authorization format"
        )
    
    token = authorization.replace("Bearer ", "", 1)
    
    user_id = valid_tokens.get(token)
    
    if user_id is None:
        raise HTTPException(
            status_code = 401,
            detail="Invalid token"
        )
        
    return {
        "user_id": user_id,
        "message": "Profile retrieved sucessfully"
    }