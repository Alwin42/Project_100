from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from .. import models, schemas
from ..database import get_db
from ..dependencies import get_current_admin

router = APIRouter()

# 1. Get all users who signed up as providers (and are NOT yet verified)
@router.get("/users/pending-providers", response_model=List[schemas.UserResponse])
def get_pending_providers(
    db: Session = Depends(get_db),
    admin: models.User = Depends(get_current_admin)
):
    # Only fetch users whose role is exactly 'provider'
    providers = db.query(models.User).filter(models.User.role == "provider").all()
    return providers

# 2. Verify a user and create a Worker entry
@router.post("/verify/{user_id}")
def verify_and_assign_worker(
    user_id: int,
    db: Session = Depends(get_db),
    admin: models.User = Depends(get_current_admin)
):
    user = db.query(models.User).filter(models.User.uid == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    existing_worker = db.query(models.Worker).filter(models.Worker.email == user.email).first()
    if existing_worker:
        raise HTTPException(status_code=400, detail="User is already a verified worker")

    # Create Worker entry
    new_worker = models.Worker(
        name=user.name,
        email=user.email,
        hashed_password=user.hashed_password, 
        city_town=user.city_town,
        contact_number=user.phone,
        verified_status=True,
        profession="Pending Assignment"
    )
    
    db.add(new_worker)
    
    #  Change role so they no longer appear in the pending list
    user.role = "verified_provider"
    
    db.commit()
    db.refresh(new_worker)
    
    return {"message": f"User {user.name} successfully verified and added to workers."}

# 3. Reject and delete a pending provider
@router.delete("/reject/{user_id}")
def reject_provider(
    user_id: int,
    db: Session = Depends(get_db),
    admin: models.User = Depends(get_current_admin)
):
    user = db.query(models.User).filter(models.User.uid == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    if user.role != "provider":
        raise HTTPException(status_code=400, detail="User is not a pending provider")

    # Delete the user from the database
    db.delete(user)
    db.commit()
    
    return {"message": f"Provider {user.name} rejected and removed."}