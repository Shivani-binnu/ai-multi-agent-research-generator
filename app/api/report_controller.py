from fastapi import APIRouter
from app.models.report_request import ReportRequest
from app.models.report_response import ReportResponse
from app.services.pipeline_service import generate_report_pipeline

router = APIRouter()

@router.post("/generate", response_model=ReportResponse)
def generate_report(request: ReportRequest):
    report = generate_report_pipeline(request.topic)

    return ReportResponse(
        topic=request.topic,
        report=report
    )