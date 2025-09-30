from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post('/users/')
async def post_users(raw_data: schemas.PostUsers, db: Session = Depends(get_db)):
    try:
        return await service.post_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/')
async def get_users(headers: Request, db: Session = Depends(get_db)):
    try:
        return await service.get_users(db, headers)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/loan_applications/loan_id/')
async def get_loan_applications_loan_id(loan_id: int, headers: Request, db: Session = Depends(get_db)):
    try:
        return await service.get_loan_applications_loan_id(db, loan_id, headers)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/user_id/')
async def get_users_user_id(user_id: int, headers: Request, db: Session = Depends(get_db)):
    try:
        return await service.get_users_user_id(db, user_id, headers)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/loan_applications/')
async def get_loan_applications(headers: Request, db: Session = Depends(get_db)):
    try:
        return await service.get_loan_applications(db, headers)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/users/user_id/')
async def delete_users_user_id(user_id: int, headers: Request, db: Session = Depends(get_db)):
    try:
        return await service.delete_users_user_id(db, user_id, headers)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v1/loan_applications/')
async def get_v1_loan_applications(headers: Request, db: Session = Depends(get_db)):
    try:
        return await service.get_v1_loan_applications(db, headers)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/users/user_id/')
async def put_users_user_id(raw_data: schemas.PutUsersUserId, headers: Request, db: Session = Depends(get_db)):
    try:
        return await service.put_users_user_id(db, raw_data, headers)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v1/loan_applications/loan_id/')
async def get_v1_loan_applications_loan_id(loan_id: int, headers: Request, db: Session = Depends(get_db)):
    try:
        return await service.get_v1_loan_applications_loan_id(db, loan_id, headers)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

