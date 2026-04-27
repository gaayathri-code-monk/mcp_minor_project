from app.models.patient import Patient, NewVisit

def update_medical_history(patient: Patient, visit: NewVisit):
    patient.medical_history.append(visit.diagnosis)
    if visit.notes:
        patient.medical_history.append(visit.notes)

def generate_summary(patient: Patient) -> str:
    return f"Patient {patient.name}, Age {patient.age}, Medical History: {', '.join(patient.medical_history)}"