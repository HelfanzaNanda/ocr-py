from fastapi import FastAPI, UploadFile, File, HTTPException
from ocr.npwp import extract_npwp
from ocr.akta import extract_akta

app = FastAPI(title="OCR Service")

@app.post("/ocr/npwp")
async def ocr_npwp(file: UploadFile = File(...)):
    try:
        content = await file.read()
        result = extract_npwp(content)
        return {"data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/ocr/akta")
async def ocr_akta(file: UploadFile = File(...)):
    try:
        content = await file.read()
        result = extract_akta(content)
        return {"data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))