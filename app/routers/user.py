from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import UserModel
from app.schemas.user import UserCreate, UserUpdate, UserCreateResponse, UserUpdateResponse, UserListResponse, UserDetailResponse

router = APIRouter(prefix="/users", tags=["users"])

# get all users data
@router.get('/', response_model=UserListResponse, status_code=status.HTTP_200_OK)
def list_users(db: Session = Depends(get_db)):
    users = db.query(UserModel).all()
    return users

# get detail of user by id
@router.get('/{user_id}', response_model=UserDetailResponse, status_code=status.HTTP_200_OK)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(UserModel).filter(UserModel.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user

# create a new user
@router.post("/", response_model=UserCreateResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    # check data user by nama and instansi
    existing_user = db.query(UserModel).filter(
        UserModel.username == user.username,
        UserModel.password == user.password
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User with the same name and institution already exists."
        )
    
    # create new user when no existing user is found
    new_user = UserModel(nama=user.nama, username=user.username, password=user.password, role=user.role)
    
    # save to database
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return new_user

# update user data by id
@router.patch("/{user_id}", response_model=UserUpdateResponse, status_code=status.HTTP_200_OK)
def update_user(user_id: int, user_update: UserUpdate, db: Session = Depends(get_db)):
    user = db.query(UserModel).filter(UserModel.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    
    # update user data
    if user_update.nama is not None:
        user.nama = user_update.nama
    if user_update.username is not None:
        user.username = user_update.username
    if user_update.password is not None:
        user.password = user_update.password
    if user_update.role is not None:
        user.role = user_update.role
    
    db.commit()
    db.refresh(user)
    
    return user

# delete user data by id
@router.delete("/{user_id}", status_code=status.HTTP_200_OK)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(UserModel).filter(UserModel.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    
    db.delete(user)
    db.commit()
    
    return {"message": "User deleted successfully"}
