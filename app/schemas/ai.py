from pydantic import BaseModel

class AIResponse(BaseModel):
    summary: str
    key_points: list[str]
    sentiment: str  # e.g., "positive", "neutral", "negative"