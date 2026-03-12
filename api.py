from fastapi import FastAPI, UploadFile, File
import shutil
import os
from embedding import generate_embedding   # your file name

app = FastAPI()

UPLOAD_DIR = "uploads"

if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

@app.get("/")
def home():
    return {"status": "AI service running"}

@app.post("/generate-embedding")
async def generate(file: UploadFile = File(...)):

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = generate_embedding(file_path)

    return result