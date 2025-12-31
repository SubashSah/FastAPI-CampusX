''' This is used when we want to create a field which is computed from other fields.
for example, if we want to create a field 'bmi'''


from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator, computed_field
from typing import Optional



class Pateint(BaseModel):
    name: str 
    email: EmailStr
    url: AnyUrl = None
    age: int
    weight: float # in kg
    height: float # in meters
    married: bool
    allergies:list[str]
    contact_details: dict[str, str]  

    @computed_field
    @property
    def bmi(self) -> float: #Note: whatever the name of function is, that will be the name of computed field for example here function name is bmi so computed field name will be bmi
        bmi = self.weight / (self.height ** 2)
        return round(bmi, 2)

   
    
    
def insert_patient(patient: Pateint):
    print(patient.name)
    print(patient.age)
    print("Patient inserted successfully.")
    
def update_patient(patient: Pateint):
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print("BMI:", patient.bmi)
    print("Patient updated successfully.")
    

pateint_info = {
                'name': 'John Doe',
                'email': 'abc@hdfc.com',
                'age': 70,
                'weight': 70.5,
                'height': 1.75,
                'married': False,
                'allergies': ['Peanuts', 'Dust'],
                'contact_details': {'phone': '123-456-7890','email': 'abc@gmail.com', 'emergency_contact': '987-654-3210'}
                }

patient1 = Pateint(**pateint_info)
update_patient(patient1)
