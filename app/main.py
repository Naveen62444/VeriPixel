"""Minimal VeriPixel development API. Not an AI detector."""
import hashlib
from fastapi import FastAPI, File, HTTPException, UploadFile

app = FastAPI(title="VeriPixel Prototype", version="0.1.0")
MAX_BYTES = 20 * 1024 * 1024
MAGIC = {"image/jpeg": lambda b: b.startswith(b"\xff\xd8\xff"),
         "image/png": lambda b: b.startswith(b"\x89PNG\r\n\x1a\n"),
         "video/mp4": lambda b: len(b) >= 12 and b[4:8] == b"ftyp"}

@app.get("/health")
def health():
    return {"status": "ok", "stage": "prototype"}

@app.post("/inspect")
async def inspect(file: UploadFile = File(...)):
    kind = file.content_type or ""
    if kind not in MAGIC:
        raise HTTPException(status_code=415, detail="Supported: JPEG, PNG, MP4")
    payload = await file.read(MAX_BYTES + 1)
    if len(payload) > MAX_BYTES:
        raise HTTPException(status_code=413, detail="File exceeds 20 MiB")
    if not MAGIC[kind](payload):
        raise HTTPException(status_code=400, detail="File signature does not match declared type")
    return {"filename": file.filename, "media_type": kind,
            "size_bytes": len(payload), "sha256": hashlib.sha256(payload).hexdigest(),
            "ai_detection": "not_implemented", "watermark_detection": "not_implemented",
            "assessment": "inconclusive"}
