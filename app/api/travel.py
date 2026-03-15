from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel
import json

from app.database import get_db
from app import crud
from app.auth.dependencies import get_current_user
from app.services.openai_service import get_travel_advice
from app.schemas.travel import TravelRequirementResponse
from app.models.travel import TravelHistory # Make sure this is created
import json
router = APIRouter(prefix="/travel", tags=["travel"])

class TravelQuery(BaseModel):
    query: str

@router.post("/advice", response_model=TravelRequirementResponse)
def get_advice(
    request: TravelQuery, 
    db: Session = Depends(get_db),
    current_user_payload: dict = Depends(get_current_user)
):
    # 1. Get the current user from DB using the email ('sub') from the JWT
    email = current_user_payload.get("sub")
    user = crud.get_user_by_email(db, email)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    # 2. Get AI advice
    advice = get_travel_advice(request.query)
    
    # 3. Save to History
    # We convert the 'advice' dict to a JSON string for storage
    new_history = TravelHistory(
        user_id=user.id,
        query=request.query,
        # response=json.dumps(advice) 
        response=advice.model_dump_json()
    )
    db.add(new_history)
    db.commit()
    db.refresh(new_history)
    
    return advice




@router.get("/history")
def get_history(
    db: Session = Depends(get_db),
    current_user_payload: dict = Depends(get_current_user)
):
    email = current_user_payload.get("sub")
    user = crud.get_user_by_email(db, email)
    
    history = db.query(TravelHistory).filter(TravelHistory.user_id == user.id).all()
    
    results = []
    for item in history:
        results.append({
            "id": item.id,
            "query": item.query,
            "created_at": item.created_at,
            "response": json.loads(item.response),
            # Accessing the user info via the relationship we defined
            "user": {
                "id": item.owner.id,
                "email": item.owner.email # Or whatever fields your User model has
            }
        })
    
    return results