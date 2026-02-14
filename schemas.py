from pydantic import BaseModel
from typing import Optional

class UsuarioSchema(BaseModel):
    nome: str
    senha: str
    email: str
    active: Optional[bool]
    admin: Optional[bool]

    class Config:
        from_attributes = True


class LoginSchema(BaseModel):
    email: str
    senha: str

    class Config:
        from_attributes = True


class PedidoSchema(BaseModel):
    userId: int

    class Config:
        from_attributes = True

class ProdutoSchema(BaseModel):
    nome: str
    descricao: str
    preco: float

    class Config:
        from_attributes = True