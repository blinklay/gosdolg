
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.database import get_db


router = APIRouter()


@router.get("/health")
async def health_check(
    session: AsyncSession = Depends(get_db),
):
    try:
        await session.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "service": "backend",
            "database": "connected",
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail={
                "status": "unhealthy",
                "database": "disconnected",
            },
        )
