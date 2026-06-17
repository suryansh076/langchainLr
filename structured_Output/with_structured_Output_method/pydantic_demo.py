from pydantic import BaseModel,EmailStr,Field
from typing import Optional

class student(BaseModel):
    name:str =Field(default='suryansh',description='this is default name for name field')
    age:Optional[int]=None
    roll:int
    email:EmailStr      


student_data={
    # 'name':'sivastava',
    'age':22,
    'roll':'333',
    'email':'suryansh@gmail.com'
}

studentobj=student(** student_data)

print(studentobj)

# we can convert pydantic object in to dict, json also

print(studentobj.model_dump())

print('---------')
print(studentobj.model_dump_json())