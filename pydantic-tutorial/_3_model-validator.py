''' Model validators are used to validate more than one field in a Pydantic model.
for example, if the age of the patient is more than 60 then emergency contact is needed. In such cases, we need nodel validators'''


from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator
from typing import Optional



class Pateint(BaseModel):
    name: str 
    email: EmailStr
    url: AnyUrl = None
    age: int
    weight: float 
    married: bool
    allergies:list[str]
    contact_details: dict[str, str]  

    @model_validator(mode='after')
    def check_emergency_contact(self):
        if self.age > 60:
            if 'emergency_contact' not in self.contact_details:
                raise ValueError('Emergency contact is required for patients older than 60')
        return self

    
    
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
                'email': 'abc@hdfc.com',
                'age': 70,
                'weight': 70.5,
                'married': False,
                'allergies': ['Peanuts', 'Dust'],
                'contact_details': {'phone': '123-456-7890','email': 'abc@gmail.com', 'emergency_contact': '987-654-3210'}
                }

patient1 = Pateint(**pateint_info)
update_patient(patient1)
