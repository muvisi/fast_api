from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
import io
import pandas as pd
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User  # your dependency that provides a DB session
# from app.models import User      # your SQLAlchemy User model

router = APIRouter()

@router.get("/users/excel")
def download_users_excel(db: Session = Depends(get_db)):
    # Query users dynamically from the database
    users = db.query(User.id, User.username, User.email).all()

    # Convert list of SQLAlchemy rows to list of dicts
    data = [{"id": u.id, "username": u.username, "email": u.email} for u in users]

    # Create a DataFrame and write to Excel
    df = pd.DataFrame(data)
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Users")
    output.seek(0)

    return StreamingResponse(
        output,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": "attachment; filename=users.xlsx"}
    )