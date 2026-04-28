from fastapi import FastAPI
from app.schemas import UserInput, TriageResponse
from app.llm_service import triage_customer_message
from app.database import SessionLocal, TriageLog
from app.utils import detect_language

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Mumz AI Triage Running"}


@app.post("/triage", response_model=TriageResponse)
def triage(input_data: UserInput):

    result = triage_customer_message(input_data.message)

    language = detect_language(input_data.message)

    db = SessionLocal()

    log = TriageLog(
        message=input_data.message,
        intent=result["intent"],
        confidence=result["confidence"]
    )

    db.add(log)
    db.commit()
    db.close()

    if result["confidence"] < 0.7:
        result["escalate"] = True

    return result