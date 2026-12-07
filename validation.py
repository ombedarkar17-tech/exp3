from pydantic import BaseModel , ValidationError

class user(BaseModel):
    id: int
    name : str
    is_active : bool = True


try:
    user(id="abc", name="omkar")
except ValidationError as e:
    print(e)


    