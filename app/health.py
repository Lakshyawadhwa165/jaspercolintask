from fastapi import APIRouter, Depends
from sqlalchemy.exc import SQLAlchemyError
from app.database import get_session

router = APIRouter()

@router.get("/health", summary="Database Health Check")
async def health_check(session=Depends(get_session)):
    try:
        await session.execute("SELECT 1")
        return {"status": "ok"}
    except SQLAlchemyError:
        return {"status": "error"}
