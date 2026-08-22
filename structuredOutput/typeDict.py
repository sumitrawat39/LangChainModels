from typing import TypedDict

class Person(TypedDict):
    name:str
    age:int


newPerson: Person={"name":"Suu","age":"21"}
print(newPerson)