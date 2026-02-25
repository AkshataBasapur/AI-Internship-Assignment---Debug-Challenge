from celery import Celery
from database import SessionLocal, Analysis
import os

celery = Celery(
    "worker",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)

@celery.task
def process_analysis(file_path, filename):

    # Simple local processing (no LLM)
    with open(file_path, "rb") as f:
        content = f.read()

    result = f"""
Executive Summary:
File processed successfully.

File Size:
{len(content)} bytes.

Investment Outlook:
Review financial metrics manually.
"""

    db = SessionLocal()

    record = Analysis(
        filename=filename,
        status="completed",
        result=result
    )

    db.add(record)
    db.commit()
    db.close()

    os.remove(file_path)

    return result