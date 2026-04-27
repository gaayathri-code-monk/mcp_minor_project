from pydantic import BaseModel
from typing import List, Optional

class Patient(BaseModel):
    id: str
    name: str
    age: int
    medical_history: List[str] = []

class NewVisit(BaseModel):
    diagnosis: str
    notes: Optional[str] = None