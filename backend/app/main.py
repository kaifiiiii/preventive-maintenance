from fastapi import HTTPException
from sqlalchemy.exc import SQLAlchemyError

from app.database import check_database
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI

app = FastAPI(title="Preventive Maintenance API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/health/db")
def health_db():
    try:
        check_database()
    except SQLAlchemyError as error:
        print("Database error:", error)
        raise HTTPException(status_code=503, detail="Database unavailable")
    return {"status": "ok"}


@app.get("/health")
def health():
    return {"status": "ok"}