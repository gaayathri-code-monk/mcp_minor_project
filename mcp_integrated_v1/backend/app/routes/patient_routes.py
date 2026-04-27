from fastapi import APIRouter, HTTPException
from app.models.patient import Patient, NewVisit
from app.services.summary_service import update_medical_history, generate_summary

router = APIRouter()

# In-memory database for demonstration purposes
patients_db = {}

@router.post("/patients")
def add_patient(patient: Patient):
    if patient.id in patients_db:
        raise HTTPException(status_code=400, detail="Patient already exists.")
    patients_db[patient.id] = patient
    return {"message": "Patient added successfully."}

@router.post("/patients/{patient_id}/visits")
def add_visit(patient_id: str, visit: NewVisit):
    if patient_id not in patients_db:
        raise HTTPException(status_code=404, detail="Patient not found.")
    patient = patients_db[patient_id]
    update_medical_history(patient, visit)
    return {"message": "Visit added successfully."}

@router.get("/patients/{patient_id}/summary")
def get_summary(patient_id: str):
    if patient_id not in patients_db:
        raise HTTPException(status_code=404, detail="Patient not found.")
    patient = patients_db[patient_id]
    summary = generate_summary(patient)
    return {"summary": summary}