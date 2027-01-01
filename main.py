from fastapi import FastAPI,UploadFile, HTTPException,Depends

from chunk import split_page_text
from config import settings
from db import save_chunks, create_table

from ingestion import extract_text

app = FastAPI(dependencies=[Depends(create_table, scope="lifespan")])


@app.post("/documents")
async def upload_document(file: UploadFile):
    if file.content_type != "application/pdf":
        raise HTTPException(415, detail="Invalid document type")
    if not file.filename:
        raise HTTPException(400, detail="File name is missing")
    extracted_text = extract_text(file.file)
    chunk_list = split_page_text(extracted_text)
    save_chunks(file.filename,chunk_list)


    return {"filename": file.filename,"file_size": file.size,"total_pages": len(extracted_text),"preview":extracted_text[0][:200],"total_chunks":len(chunk_list)}


@app.get("/health")
async def health():
    return {"status": "Healthy"}