from fastapi import FastAPI
from config import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES, bcrypt_context, oauth2_schema

app = FastAPI()

from auth_routes import auth_router
from orders_routes import orders_router

app.include_router(auth_router)
app.include_router(orders_router)