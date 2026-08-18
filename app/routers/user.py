from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import UserModel
from app.schemas.user import UserCreate, UserUpdate, UserCreateResponse, UserUpdateResponse

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/", response_model=UserCreateResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    # check data user by nama and instansi
    existing_user = db.query(UserModel).filter(
        UserModel.nama == user.nama,
        UserModel.instansi == user.instansi
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User with the same name and institution already exists."
        )
    
    # create new user when no existing user is found
    new_user = UserModel(nama=user.nama, instansi=user.instansi)
    
    # save to database
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return new_user