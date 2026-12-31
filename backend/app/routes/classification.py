from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from ..services.anonymizer import anonymize
from ..services.classifier import classify

router = APIRouter()

class TextIn(BaseModel):
    text: str

@router.post("/classify")
def classify_text(body: TextIn):
    result = classify(anonymize(body.text))
    if result is None:
        raise HTTPException(503, "No trained model yet")
    return result
