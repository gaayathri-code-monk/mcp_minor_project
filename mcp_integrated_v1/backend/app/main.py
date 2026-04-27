from fastapi import FastAPI
from app.routes.patient_routes import router as patient_router

app = FastAPI()

app.include_router(patient_router, prefix="/api", tags=["Patients"])

@app.get("/")
def root():
    return {"message": "Medical Summary AI Backend is running."}