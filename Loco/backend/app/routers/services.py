from ..dependencies import get_current_user # or get_current_worker if you made one
from ..models import Worker

@router.post("/services/create")
def create_service(
    service_data: schemas.ServiceCreate,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # 1. Check if user is a verified worker
    is_worker = db.query(Worker).filter(Worker.email == current_user.email).first()
    
    if not is_worker:
        raise HTTPException(
            status_code=403, 
            detail="Only verified workers can post services. Please contact admin."
        )

    # 2. Create service...
    new_service = models.Service(
        uid=current_user.uid, # Link to user
        wid=is_worker.wid,    # Link to worker
        service_title=service_data.title,
        # ...
    )
    db.add(new_service)
    db.commit()
    return {"message": "Service posted successfully"}