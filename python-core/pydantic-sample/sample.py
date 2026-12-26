from pydantic import BaseModel
from typing import Optional
# basemodel class will throw the eror whenever the variable assign with wrong values
class Person(BaseModel):
    # age:int | None = None
    name:str | None = None
    address:str | None = None
    # phone:int | None = None
    phone:Optional[int] =456464654

try:
    # creating object
    person1 = Person(
    name="adfads"
    )
    # error as the age is not set in the class(baseModel)
    person1.age=25

    person2 = Person(
        name="adfads",address="some address"
    )
    print(person1.address)
    # print(person2.age)
    print(person2.phone)
except Exception as e:
    print(e)

print("code completed")