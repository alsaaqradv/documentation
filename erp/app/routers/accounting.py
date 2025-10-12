from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from .. import models
from ..database import get_db

router = APIRouter(prefix="/accounting", tags=["accounting"])


@router.get("/journals")
def list_entries(db: Session = Depends(get_db)):
    return db.query(models.JournalEntry).all()
