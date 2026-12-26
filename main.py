from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Attendance(BaseModel):
    student_name: str
    status: str  # 'Present' یا 'Absent'

@app.post("/attendance")
def mark_attendance(data: Attendance):
    if data.status == "Absent":
        # یہاں والدین کو الرٹ بھیجنے کا عمل آئے گا
        return {"status": "Alert Sent", "message": f"{data.student_name} غیر حاضر ہے"}
    return {"status": "Success", "message": f"{data.student_name} حاضر ہے"}
