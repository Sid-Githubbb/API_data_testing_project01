# app/models/user_models.py
from pydantic import BaseModel

class UserResponse(BaseModel):
    id: int
    name: str
    age: int


#💡 This is your data contract.
#Defines what a valid user response looks like

# What FastAPI does with it
# Before sending the response:
# Checks if id exists and is int
# Checks if name exists and is str
# Checks if age exists and is int
#If anything is wrong → API fails before sending data.
#This is identical to:
# Table schema
# JSON schema
# Contract testing