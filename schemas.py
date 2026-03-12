from pydantic import BaseModel
from datetime import date,time

class BookAppointment(BaseModel):
    patient_id: int
    notes: str | None=None

class AppointmentResponse(BaseModel):
    id: int
    patient_id: int
    doctor_id: int
    date: date
    time: time
    status: str
    notes: str | None=None
    class Config:
        from_attributes= True

class DoctorCreate(BaseModel):
    name: str

class DoctorResponse(BaseModel):
    id: int
    name: str
    class Config:
        from_attributes= True

class PatientCreate(BaseModel):
    name: str

class PatientResponse(BaseModel):
    id: int
    name:str
    class Config:
        from_attributes= True

class UpdateStatus(BaseModel):
    status: str