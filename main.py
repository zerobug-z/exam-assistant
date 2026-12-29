from fastapi import FastAPI,UploadFile, HTTPException
from config import settings

from ingestion import extract_text

app = FastAPI()


@app.post("/documents")
async def upload_document(file: UploadFile):
    if file.content_type != "application/pdf":
        raise HTTPException(415, detail="Invalid document type")
    extracted_text = extract_text(file.file)

    return {"filename": file.filename,"file_size": file.size,"total_pages": len(extracted_text),"preview":extracted_text[0][:200]}




@app.get("/health")
async def health():
    return {"status": "Healthy"}