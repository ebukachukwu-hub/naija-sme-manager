
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.business import Business
from app.schemas.business import BusinessCreate


router = APIRouter(
    prefix="/businesses",
    tags=["Businesses"]
)


@router.post("/", status_code=status.HTTP_201_CREATED)
def register_business(
    business_data: BusinessCreate,
    db: Session = Depends(get_db)
):
    # Check whether the email is already registered
    existing_business = db.query(Business).filter(
        Business.email == business_data.email
    ).first()

    if existing_business:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A business with this email already exists."
        )

    # Create a new business record
    new_business = Business(
        name=business_data.name,
        email=str(business_data.email),
        business_type=business_data.business_type
    )

    # Save the business to the database
    db.add(new_business)
    db.commit()
    db.refresh(new_business)

    return {
        "message": "Business registered successfully!",
        "business": {
            "id": new_business.id,
            "name": new_business.name,
            "email": new_business.email,
            "business_type": new_business.business_type
        }
    }
