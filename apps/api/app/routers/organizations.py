from fastapi import APIRouter, HTTPException

router = APIRouter()

@router.get("/")
async def list_organizations():
    raise HTTPException(status_code=501, detail="Not Implemented")

@router.get("/{id}")
async def get_organization(id: str):
    raise HTTPException(status_code=501, detail="Not Implemented")
