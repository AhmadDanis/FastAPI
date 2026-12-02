from fastapi import FastAPI, HTTPException,UploadFile, File
from fastapi.staticfiles import StaticFiles
import os
import shutil #file handling

app = FastAPI()

#step 1- Ensure upload folder exists
upload_folder = "uploads"
if not os.path.exists(upload_folder):
    os.makedirs(upload_folder)

#step2 -Static file setup
app.mount("/files", StaticFiles(directory=upload_folder), name="files")

#step 3- Upload file api

@app.post("/upload")
def upload_file(file: UploadFile = File(...)):
    filename = file.filename
    file_path = os.path.join(upload_folder, filename)

    if not filename:
        raise HTTPException(status_code=400, detail="file not selected")

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        return {"message": "File uploaded successfully", "filename": filename, 
                "file_url": f"http://127.0.0.1:8000/files/{filename}"
                }

#step 4 - get file URL
@app.get("/files/{filename}")
def get_file(filename: str):
    file_path = os.path.join(upload_folder, filename)
    
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")

    return {"file_url": f"http://127.0.0.1:8000/files/{filename}"}

@app.get("/")
def home():
    return {"message": "Welcome to the File Upload API is running"}

    
    

