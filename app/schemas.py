from pydantic import BaseModel


class UserInput(BaseModel):
    message: str


class TriageResponse(BaseModel):
    intent: str
    urgency: str
    sentiment: str
    suggested_action: str
    escalate: bool
    confidence: float
    suggested_reply: str