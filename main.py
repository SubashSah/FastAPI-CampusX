from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal, Optional
import json

app = FastAPI()

class Patient(BaseModel):
    id: Annotated[str, Field(...,description='ID of the patient', example='P001')]
    name: Annotated[str,Field(...,description='Name of the patient')]
    city: Annotated[str,Field(...,description='City of the patient')]
    age: Annotated[int,Field(...,gt=0,lt=120,description='Age of the patient', example=30)]
    gender: Annotated[Literal['male', 'female', 'other'], Field(..., description='Gender of the patient')]
    height: Annotated[float, Field(..., gt=0, description='Height of the patient in m')]       
    weight: Annotated[float, Field(..., gt=0, description='Weight of the patient in kg')]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight / (self.height ** 2), 2)
        return bmi
    
    @computed_field
    @property
    def verdict(self) -> str:
        if self.bmi < 18.5:
            return "Underweight"
        elif 18.5 <= self.bmi < 24.9:
            return "Normal weight"
        elif 25 <= self.bmi < 29.9:
            return "Overweight"
        else:
            return "Obese"    
        
class PatientUpdate(BaseModel):
    name: Annotated[Optional[str],Field(default=None)]
    city: Annotated[Optional[str],Field(default=None)]
    age: Annotated[Optional[int],Field(default=None)]
    gender: Annotated[Optional[Literal['male', 'female', 'other']], Field(default=None)]
    height: Annotated[Optional[float], Field(default=None)]       
    weight: Annotated[Optional[float],Field(default=None)]

def load_data():
    with open('patients.json', 'r') as file:
        data = json.load(file)
    return data

def save_data(data):
    with open('patients.json', 'w') as file:
        json.dump(data, file)

@app.get("/")
def hello():
    return {"message": "Patient Management System API"}


@app.get("/about")
def about():
    return {"message": "A fully functional API to manage patient records."}

@app.get("/view")
def view():
    data=load_data()
    return data

@app.get("/view/{patient_id}")
def view_patient(patient_id: str = Path(..., description="The ID of the patient to retrieve", example="P001")):
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404, detail="Patient not found")

@app.get("/view_sorted")
def view_sorted(sort_by: str = Query(..., description="Sort by 'height', 'weight' or 'bmi'"), order_by: str = Query("asc", description="Order 'asc' or 'desc'")):
    data=load_data()
    valid_fields = ['height', 'weight', 'bmi']
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f"Invalid sort_by field. Must be one of {valid_fields}")
    if order_by not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail="Invalid order. Must be 'asc' or 'desc'")   
    
    reverse_order = True if order_by == 'desc' else False
    sorted_data = dict(sorted(data.items(), key=lambda item: item[1][sort_by], reverse=reverse_order))
    return sorted_data


@app.post('/create')
def create_patient(patient: Patient):
    # load existing data
    data = load_data()
    # check if patient with same id already exists
    if patient.id in data:
        raise HTTPException(status_code=400, detail="Patient with this ID already exists")
    # add new patient to the database
    data[patient.id] = patient.model_dump(exclude=['id'])

    # save updated data back to the json file
    save_data(data)
    return JSONResponse(status_code=201,content={"message": "Patient created successfully"} )

@app.put('/update/{patient_id}')
def update_patient(patient_id: str ,patient_update: PatientUpdate):

    data = load_data()
    print("DEBUG update_patient -> patient_id:", repr(patient_id))
    print("DEBUG update_patient -> keys in data:", list(data.keys()))


    if patient_id not in data:
        raise HTTPException(status_code=404, detail="Patient not found")
    
    existing_patient_data = data[patient_id]
    updated_data = patient_update.model_dump(exclude_unset=True) #convert pydantic object to dict and exclude unset fields
    
    for key, value in updated_data.items():
        existing_patient_data[key] = value

    existing_patient_data['id'] = patient_id  
    # Recreate the Patient object to recalculate computed fields
    patient_pydantic_obj = Patient(**existing_patient_data)  
    # convert back to dict excluding 'id'
    existing_patient_data = patient_pydantic_obj.model_dump(exclude=['id'])
    
    data[patient_id] = existing_patient_data
    save_data(data)
    return JSONResponse(status_code=200,content={"message": "Patient updated successfully"} )

@app.delete('/delete/{patient_id}')
def delete_patient(patient_id: str):
    data = load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404, detail="Patient not found")
    del data[patient_id]
    save_data(data)
    return JSONResponse(status_code=200,content={"message": "Patient deleted successfully"} )