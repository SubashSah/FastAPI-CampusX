'''
It is used to export the data in json format or dictionary format.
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

temp = patient1.model_dump()  # Convert to dictionary
print(temp)
print(type(temp))

temp_json = patient1.model_dump_json()  # Convert to JSON
print(temp_json)
print(type(temp_json))

 # If we want to save only specific fields in dictionary or json format, we can use 'include' parameter
# temp_include = patient1.model_dump(include={'name', 'age'}) 

# Similarly if we want to exclude specific fields, we can use 'exclude' parameter 