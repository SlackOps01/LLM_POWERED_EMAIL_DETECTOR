from fastapi import FastAPI, UploadFile
from .ai import get_threat_data


app = FastAPI(
    title="AI App"
)


@app.post("/")
async def submit_email(file: UploadFile):
    file_bytes = await file.read()
    file_data = file_bytes.decode("utf-8")
    threat_data = get_threat_data(file_data)
    return threat_data
    