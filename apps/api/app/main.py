from fastapi import FastAPI
from app.routers import auth, organizations, health

app = FastAPI()

app.include_router(auth.router)
app.include_router(organizations.router)
app.include_router(health.router)

@app.get("/")
async def root():
    return {"message": "Welcome to the API"}
