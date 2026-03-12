from database import Base
from sqlalchemy.orm import relationship
from sqlalchemy import Column, Integer, String, Date, ForeignKey, Time, UniqueConstraint

class Patient(Base):
    __tablename__= "patients"
    id= Column(Integer, primary_key= True, index= True)
    name= Column(String, nullable= False)

    appointments= relationship("Appointment", back_populates= "patient")

class Doctor(Base):
    __tablename__= "doctors"
    id= Column(Integer, primary_key= True, index= True)
    name= Column(String, nullable= False)

    appointments= relationship("Appointment", back_populates= "doctor")

class Appointment(Base):
    __tablename__= "appointments"
    __table_args__= (UniqueConstraint("doctor_id", "date", "time"),)
    id= Column(Integer, primary_key= True, index= True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False, index= True)
    doctor_id = Column(Integer, ForeignKey("doctors.id"), nullable=False, index= True)
    date= Column(Date, nullable= False)
    time= Column(Time, nullable= False)
    status= Column(String, nullable= False, default= "Booked")
    notes= Column(String, nullable= True)

    patient= relationship("Patient", back_populates= "appointments")
    doctor= relationship("Doctor", back_populates= "appointments")