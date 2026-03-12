# 🏥 Doctor Appointment Scheduling API

A simple backend system for managing hospital appointments.

This project was built as a way to **push my backend development skills** and experiment with how real-world scheduling systems can be designed using APIs, database constraints, and automated logic.

The idea was to simulate how hospitals schedule appointments between **patients and doctors** while enforcing real-world rules like time windows, availability, and preventing double bookings.

---

## 🚀 Project Idea

The system allows patients to book appointments while the backend automatically applies scheduling rules.

Instead of letting users manually choose everything, the system enforces a **structured scheduling framework** that handles:

* Automatic doctor assignment
* Automatic appointment date generation
* Valid booking hours
* Prevention of double bookings
* Appointment status updates

The goal was to build something slightly **smarter than a simple CRUD API**.

---

## ⏱️ Scheduling Logic

The appointment scheduling follows a few rules.

### 📅 Automatic Date Assignment

When an appointment is created, the system automatically schedules it **three days after the booking date**.

---

### 👨‍⚕️ Doctor Selection

Doctors are assigned automatically by the backend based on availability.

---

### 🕙 Booking Time Window

Doctors can only be booked between:

10:00 AM → 4:30 PM

Appointments outside this range are not allowed.

---

### ⏳ Appointment Spacing

Each appointment slot includes a **1 hour 30 minute buffer** to ensure doctors are not booked back-to-back without enough consultation time.

---

### 🛑 Double Booking Protection

The system prevents a doctor from having two appointments at the same time.

This is enforced at the database level using a **Unique Constraint**:

(doctor_id, date, time)

This ensures the database itself rejects duplicate bookings.

---

## 🔌 API Endpoints

### 📌 Create Appointment

POST /api/v1/create_appointment

Creates a new appointment and applies the scheduling logic automatically.

---

### 👨‍⚕️ Get Doctor Appointments

GET /api/v1/doctors/{doctor_id}/appointments

Returns all appointments assigned to a specific doctor.

---

### 🔍 Filter Appointments by Status

GET /api/v1/appointments/{status}

Retrieve appointments by status such as:

booked
completed
cancelled

---

### ✏️ Update Appointment Status

PUT /api/v1/appointments/{appointment_id}/status

Allows doctors to update the progress of an appointment (for example **booked → completed**).

---

## 🗄️ Database Design

The system uses three main tables.

### Patients

id
name

---

### Doctors

id
name

---

### Appointments

id
patient_id
doctor_id
date
time
status

Relationships are handled using **SQLAlchemy ORM relationships**.

---


⚡ Quick Start

Clone the repository

git clone https://github.com/ErA-16/doctor-appointment-api.git

Move into the project folder

cd doctor-appointment-api

Install dependencies

pip install -r requirements.txt

Run the server

uvicorn main:app --reload

Open the API documentation

http://localhost:8000/docs


---


## ⚙️ Tech Stack

* **FastAPI**
* **SQLAlchemy**
* **SQLite**
* **Pydantic**
* **Pandas** (used for seeding the database)

---

## 🎯 Purpose of the Project

This project was mainly built to practice:

* API design
* database relationships
* backend scheduling logic
* database constraints
* building structured backend systems

It helped me move beyond simple CRUD APIs and think more about **real-world backend logic and constraints**.

---

## 🔮 Future Improvements

Some possible future additions include:

* authentication for doctors and patients
* smarter doctor availability detection
* pagination for large appointment lists
* appointment reminders
* calendar integrations