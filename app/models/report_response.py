from pydantic import BaseModel

class ReportResponse(BaseModel):
    topic: str
    report: str