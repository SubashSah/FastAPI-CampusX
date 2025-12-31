''' Field validators are used to validate and modify single fields in a Pydantic model.
for example, if we want to validate email which is a single field, transform name to uppercase etc.'''


from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator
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

    # function to check whether email domain is valid or not
    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        valid_domains = ['hdfc.com', 'icici.com']
        domain_name = value.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError(f'Email domain must be one of {valid_domains}')
        
        return value
    
    # function to convert name to uppercase
    @field_validator('name')
    @classmethod
    def name_uppercase(cls, value):
        return value.upper()
    
    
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
                'age': 30,
                'weight': 70.5,
                'married': False,
                'allergies': ['Peanuts', 'Dust'],
                'contact_details': {'phone': '123-456-7890','email': 'abc@gmail.com'}
                }

patient1 = Pateint(**pateint_info)
update_patient(patient1)
