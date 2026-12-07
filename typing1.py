from pydantic import BaseModel , EmailStr
from typing import Optional

class user(BaseModel):
    age : int
    email : EmailStr
    is_active : bool = True
    nickname : Optional[str] = None


user_data = {
    "age": 25,
    'email': 'om@example.com',
    "is_active": True,

}

user = user(**user_data)
print(user.age)
print(user.model_dump())


    