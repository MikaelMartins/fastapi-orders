from fastapi import HTTPException, status, Depends
from sqlalchemy.orm import sessionmaker
from jose import jwt, JWTError, ExpiredSignatureError
from models import db, Usuario
from config import ALGORITHM, SECRET_KEY, oauth2_schema

def openSession():
    try:
        Session = sessionmaker(bind=db)
        session = Session()
        yield session
    finally:
        session.close()

def verify_token(token: str = Depends(oauth2_schema), session = Depends(openSession)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Token expirado ou inválido",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = jwt.decode(token, SECRET_KEY, ALGORITHM)
        userId = int(payload.get("sub"))
        user = session.query(Usuario).filter(Usuario.id == userId).first()

        if user is None:
            raise credentials_exception
        
        return user
        
    except ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token expirado",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    except JWTError as error:
        print(error)
        raise credentials_exception
