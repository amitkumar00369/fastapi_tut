import email
from http.client import HTTPResponse
from fastapi import Depends, HTTPException
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from db.connection import get_db
from src.validations.user_register import UserRegisterSchema, UserResponseSchema,deleteUser
from src.model.user import UserModel
from src.utils.password import hash_password
from src.validations.error import ErrorResponse
from sqlalchemy import desc

def create_user(user_data: UserRegisterSchema, db: Session = Depends(get_db)) -> UserResponseSchema:
    # Hash password
    print(user_data)
    hashed_pwd = hash_password(user_data.password)
    userData = db.query(UserModel).filter(UserModel.email == user_data.email).first()

    if userData:
        raise HTTPException(status_code=400, detail={"message": "User already exists", "field": "email"})
    userName= db.query(UserModel).filter(UserModel.username == user_data.username).first()

    if userName:
        raise HTTPException(status_code=400, detail={"message": "User already exists", "field": "username"})


    new_user = UserModel(
        username=user_data.username,
        email=user_data.email,
        full_name=getattr(user_data, "full_name", None),
        hashed_password=hashed_pwd,
        is_active=1,
        is_superuser=0,
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user   # Will be converted to UserResponseSchema (thanks to orm_mode)

def getUser(db:Session=Depends(get_db)):
    try:
        users = db.query(UserModel).order_by(desc(UserModel.id)).all()
        return users
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
def delete_User(user_id: int,db:Session=Depends(get_db)):
    try:
            # filter user by id
            user = db.query(UserModel).filter(UserModel.id == user_id).first()
            
            if not user:
                raise HTTPException(status_code=404, detail={"message": "User not found", "field": "id"})
            
            db.delete(user)
            db.commit()
            
            return JSONResponse(
                status_code=200,
                content={"message": "User deleted successfully", "id": user_id}
            )
    except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
