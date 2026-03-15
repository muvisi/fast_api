from fastapi import APIRouter
from fastapi.responses import StreamingResponse
import io
import pandas as pd

router = APIRouter(prefix="/files", tags=["files"])

@router.get("/users/excel")
def download_users_excel():
    # Replace with actual DB query
    data = [
        {"id": 1, "username": "alice", "email": "alice@example.com"},
        {"id": 2, "username": "bob", "email": "bob@example.com"},
    ]
    df = pd.DataFrame(data)
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Users")
    output.seek(0)
    return StreamingResponse(output, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers={"Content-Disposition": "attachment; filename=users.xlsx"})