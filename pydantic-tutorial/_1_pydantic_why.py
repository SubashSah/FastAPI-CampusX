from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import Optional

# Concept of Annotation leftfor now.

class Pateint(BaseModel):
    name: str =Field(max_length=50)
    email: EmailStr
    url: Optional[AnyUrl] = None
    age: int = Field(gt=0, lt=120)
    weight: float = Field(gt=0)
    married: bool
    allergies: Optional[list[str]] = None   #in older versions of python(<3.8) use List[str] with *from typing import List*
    contact_details: dict[str, str]  #in older versions of python(<3.8) use Dict[str, str] with *from typing import Dict*


def insert_patient(patient: Pateint):
    print(patient.name)
    print(patient.age)
    print("Patient inserted successfully.")
    
def update_patient(patient: Pateint):
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print("Patient updated successfully.")
    

pateint_info = {
                'name': 'John Doe',
                'email': 'abc@gmail.com',
                'age': 30,
                'weight': 70.5,
                'married': False,
                'allergies': ['Peanuts', 'Dust'],
                'contact_details': {'phone': '123-456-7890','email': 'abc@gmail.com'}
                }

patient1 = Pateint(**pateint_info)
update_patient(patient1)
