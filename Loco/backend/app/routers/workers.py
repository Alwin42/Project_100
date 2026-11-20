from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import models, schemas
from ..database import get_db
from ..dependencies import get_current_worker

router = APIRouter()

@router.get("/me", response_model=schemas.WorkerResponse)
def read_worker_me(current_worker: models.Worker = Depends(get_current_worker)):
    return current_worker