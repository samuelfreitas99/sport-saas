from fastapi import APIRouter, HTTPException

router = APIRouter()

@router.post("/login")
async def login():
    raise HTTPException(status_code=501, detail="Not Implemented")

@router.post("/refresh")
async def refresh():
    raise HTTPException(status_code=501, detail="Not Implemented")

@router.get("/me")
async def me():
    raise HTTPException(status_code=501, detail="Not Implemented")
