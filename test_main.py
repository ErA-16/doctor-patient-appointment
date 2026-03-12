import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from database import Base
from main import app, get_db

TEST_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(TEST_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db
Base.metadata.create_all(bind=engine)
client = TestClient(app)


def test_register_doctor():
    response = client.post("/api/v1/register_doctor", json={"name": "Dr. Smith"})
    assert response.status_code == 200
    assert response.json()["name"] == "Dr. Smith"


def test_register_patient():
    response = client.post("/api/v1/register_patient", json={"name": "John Doe"})
    assert response.status_code == 200
    assert response.json()["name"] == "John Doe"


def test_book_appointment():
    # Create doctor and patient first
    doctor = client.post("/api/v1/register_doctor", json={"name": "Dr. Jones"}).json()
    patient = client.post("/api/v1/register_patient", json={"name": "Jane Doe"}).json()

    response = client.post("/api/v1/create_appointment", json={
        "patient_id": patient["id"]
    })
    assert response.status_code == 200
    assert response.json()["patient_id"] == patient["id"]
    assert response.json()["status"] == "Booked"


def test_book_appointment_invalid_patient():
    response = client.post("/api/v1/create_appointment", json={
        "patient_id": 9999
    })
    assert response.status_code == 404


def test_update_appointment_status():
    doctor = client.post("/api/v1/register_doctor", json={"name": "Dr. Brown"}).json()
    patient = client.post("/api/v1/register_patient", json={"name": "Bob"}).json()

    appointment = client.post("/api/v1/create_appointment", json={
        "patient_id": patient["id"]
    }).json()

    response = client.put(f"/api/v1/appointments/{appointment['id']}/status", json={
        "status": "Completed"
    })
    assert response.status_code == 200
    assert response.json()["status"] == "Completed"