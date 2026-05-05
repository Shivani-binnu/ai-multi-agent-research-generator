from fastapi import FastAPI
from app.api.report_controller import router

app = FastAPI()

app.include_router(router)