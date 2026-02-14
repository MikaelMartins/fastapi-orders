from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2, OAuth2PasswordRequestForm
from models import Usuario
from dependencies import openSession, verify_token
from config import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES, bcrypt_context
from schemas import UsuarioSchema, LoginSchema
from sqlalchemy.orm import Session
from jose import jwt
from datetime import datetime, timedelta, timezone

auth_router = APIRouter(prefix="/auth", tags=["Autenticação"])

def create_token(userId: int, token_duration=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)):
    expiration_date = datetime.now(timezone.utc) + token_duration
    dic_info = {"sub": str(userId), "exp": expiration_date}
    encoded_jwt = jwt.encode(dic_info, SECRET_KEY, ALGORITHM)
    return encoded_jwt

@auth_router.post("/sign-up")
async def signUp(usuario_schema: UsuarioSchema, session: Session = Depends(openSession)):
    """ Criar Novo Usuario """
    user = session.query(Usuario).filter(Usuario.email == usuario_schema.email).first()

    if user:
        # error status code
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Já Existe Um Usuario Cadastrado Com Esse Email"
        )
    else:
        senha_encrypted = bcrypt_context.hash(usuario_schema.senha)
        new_user = Usuario(usuario_schema.nome, usuario_schema.email, senha_encrypted)
        session.add(new_user)
        session.commit()
        return {"menssagem":"Usuario Criado Com Sucesso", "id": new_user.id}
    
@auth_router.post("/login")
async def login(login_schema: LoginSchema, session: Session =  Depends(openSession)):
    """ Logar no Sistema """
    user = session.query(Usuario).filter(Usuario.email == login_schema.email).first()

    if user and bcrypt_context.verify(login_schema.senha, user.senha):
        # Retorn Token
        access_token = create_token(user.id)
        refresh_token = create_token(user.id, timedelta(days=7))
        return {
            "access_token": access_token, 
            "refresh_token": refresh_token, 
            "token_type": "bearer"}
    else:
        # ERROR UNAUTHORIZED LOGIN
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="credenciais fornecidas são inválidas"
        )
    
@auth_router.post("/login-form")
async def login_form(form_data: OAuth2PasswordRequestForm = Depends(), session: Session =  Depends(openSession)):
    """ Logar no Sistema """
    user = session.query(Usuario).filter(Usuario.email == form_data.username).first()

    if user and bcrypt_context.verify(form_data.password, user.senha):
        # Retorn Token
        access_token = create_token(user.id)
        return {
            "access_token": access_token,
            "token_type": "bearer"}
    else:
        # ERROR UNAUTHORIZED LOGIN
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="credenciais fornecidas são inválidas"
        )

@auth_router.get("/refresh")
async def user_refresh_token(user: int = Depends(verify_token)):
    access_token = create_token(user.id)
    return {
        "access-token": access_token, 
        "token_type": "Bearer"
    }
