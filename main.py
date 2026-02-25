from fastapi import FastAPI, UploadFile, File
import os
import uuid

from worker import process_analysis
from database import SessionLocal, Analysis

# ✅ FIRST create FastAPI app
app = FastAPI()


@app.get("/")
def root():
    return {"message": "Financial Document Analyzer API is running"}


@app.post("/analyze")
async def analyze_document(file: UploadFile = File(...)):

    os.makedirs("data", exist_ok=True)

    file_id = str(uuid.uuid4())
    file_path = f"data/{file_id}.pdf"

    # Save uploaded file
    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)

    # Add initial DB record
    db = SessionLocal()
    record = Analysis(
        filename=file.filename,
        status="processing",
        result=""
    )
    db.add(record)
    db.commit()
    db.close()

    # Send task to Celery
    task = process_analysis.delay(file_path, file.filename)

    return {
        "message": "Analysis started",
        "task_id": task.id
    }


@app.get("/status/{task_id}")
def get_status(task_id: str):
    from worker import celery
    task = celery.AsyncResult(task_id)

    return {
        "task_id": task_id,
        "status": task.status,
        "result": task.result if task.successful() else None
    }