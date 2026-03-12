from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import Base, SessionLocal, engine
from schemas import DoctorCreate, DoctorResponse, PatientCreate, PatientResponse,AppointmentResponse, BookAppointment, UpdateStatus
from models import Doctor, Patient, Appointment
from datetime import date, time, timedelta, datetime

app = FastAPI()

Base.metadata.create_all(bind= engine)

def get_db():
    db= SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/api/v1/register_doctor", response_model= DoctorResponse)
def doctor_registration(doctor:DoctorCreate, db: Session= Depends(get_db)):
    db_doctor= Doctor(
        name= doctor.name
    )
    db.add(db_doctor)
    db.commit()
    db.refresh(db_doctor)
    return db_doctor

@app.post("/api/v1/register_patient", response_model= PatientResponse)
def patient_registation(patient: PatientCreate, db: Session= Depends(get_db)):
    db_patient= Patient(
        name= patient.name
    )
    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)
    return db_patient

@app.post("/api/v1/create_appointment", response_model= AppointmentResponse)
def appointment_creation(appointment: BookAppointment, db: Session= Depends(get_db)):
    patient = db.query(Patient).filter(Patient.id == appointment.patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    
    appointment_date= date.today() + timedelta(days=3)
    doctors= db.query(Doctor).all()
    for doctor in doctors:
        existing_appointments= db.query(Appointment).filter(
            Appointment.doctor_id == doctor.id,
            Appointment.date == appointment_date
        ).all()
        if not existing_appointments:
            next_time= time(10, 0)
        else:
            last_time = max(a.time for a in existing_appointments)
            last_datetime = datetime.combine(appointment_date, last_time)
            next_datetime = last_datetime + timedelta(hours=1, minutes=30)
            next_time = next_datetime.time()
        if next_time <= time(15, 30):

            db_appointment = Appointment(
                patient_id=appointment.patient_id,
                doctor_id=doctor.id,
                date=appointment_date,
                time=next_time,
                status="Booked",
                notes= appointment.notes
            )

            db.add(db_appointment)
            db.commit()
            db.refresh(db_appointment)
            return db_appointment
    raise HTTPException(status_code=400, detail="No slots available today, please come back tomorrow")

@app.get("/api/v1/doctors", response_model= list[DoctorResponse])
def list_doctors(db: Session= Depends(get_db)):
    doctors= db.query(Doctor).all()
    return doctors

@app.get("/api/v1/patients", response_model= list[PatientResponse])
def list_patients(db: Session= Depends(get_db)):
    patients= db.query(Patient).all()
    return patients

@app.get("/api/v1/doctors/{doctor_id}/appointments", response_model= list[AppointmentResponse])
def get_appointments_by_doctor(doctor_id: int, db: Session= Depends(get_db)):
    doctor= db.query(Doctor).filter(Doctor.id == doctor_id).first()
    if not doctor:
        raise HTTPException(status_code= 404, detail= "Doctor does not exist")
    return doctor.appointments

@app.get("/api/v1/patients/{patient_id}/appointments", response_model= list[AppointmentResponse])
def get_appointment_for_patient(patient_id: int, db: Session= Depends(get_db)):
    patient= db.query(Patient).filter(Patient.id == patient_id).first()
    if not patient:
        raise HTTPException(status_code= 404, detail= "Patient not found")
    return patient.appointments

@app.get("/api/v1/appointments", response_model=list[AppointmentResponse])
def list_appointments(status: str | None = None, db: Session = Depends(get_db)):
    query = db.query(Appointment)
    if status:
        query = query.filter(Appointment.status == status)
    return query.all()

@app.put("/api/v1/appointments/{appointment_id}/status", response_model= AppointmentResponse)
def update_appointment_status(appointment_id: int, appointment: UpdateStatus, db: Session = Depends(get_db)):
    db_appointment= db.query(Appointment).filter(Appointment.id == appointment_id).first()
    if not db_appointment:
        raise HTTPException(status_code= 404, detail= "Appointment does not exist")
    db_appointment.status= appointment.status
    db.commit()
    db.refresh(db_appointment)
    return db_appointment