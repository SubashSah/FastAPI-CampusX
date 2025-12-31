'''
It is used when we want to use a model's field inside another model.
'''

from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str
    pin: str

class patient(BaseModel):
    name: str
    age: int
    address: Address  # Nested model


address_dict = {
    'city': 'New York',
    'state': 'NY',
    'pin': '10001'
}

address1 = Address(**address_dict)

patient_dict = {
    'name': 'John Doe',
    'gender': 'male',
    'age': 30,
    'address': address1
}

patient1 = patient(**patient_dict)

print(patient1)
print(patient1.address.city)
print(patient1.address.state)   
print(patient1.address.pin)