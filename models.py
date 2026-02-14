from sqlalchemy import create_engine, Column, Integer, Float, String, Boolean, ForeignKey
from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy_utils import ChoiceType

# Configuração do banco de dados
db = create_engine("sqlite:///./database.db", connect_args={"check_same_thread": False})

# Base para os modelos do SQLAlchemy
base = declarative_base()

# Criar as clases/tabelas no banco de dados
# Usuario
# Pedido
# Produto

class Usuario(base):
    __tablename__ = "usuarios"
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    nome = Column("nome", String)
    email = Column("email", String, nullable=False, unique=True)
    senha = Column("senha", String)
    active = Column("active", Boolean, default=True)
    admin = Column("admin", Boolean, default=False)

    def __init__(self, nome: str, email: str, senha: str, active: bool = True, admin: bool = False):
        self.nome = nome
        self.email = email
        self.senha = senha
        self.active = active
        self.admin = admin


class Pedido(base):
    __tablename__ = "pedidos"

    # STATUS_CHOICES = (
    #     ("pendente", "Pendente"),
    #     ("cancelado", "Cancelado"),
    #     ("finalizado", "Finalizado"),
    # )

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    usuario_id = Column("usuario_id", Integer, ForeignKey("usuarios.id"))
    status = Column("status", String, default="pendente") # pendente, canselado, finalizado
    preco = Column("preco", Float)
    itens = relationship("Produto", backref="pedido", cascade="all, delete")

    def __init__(self, usuario_id: int, preco: float = 0, status: str = "pendente"):
        self.usuario_id = usuario_id
        self.preco = preco
        self.status = status

    def calcular_preco(self):
        preco_total = 0
        for item in self.itens:
            preco_total += item.preco
        self.preco = preco_total

class Produto(base):
    __tablename__ = "produtos"
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    nome = Column("nome", String)
    descricao = Column("descricao", String)
    preco = Column("preco", Float)
    pedido_id = Column(Integer, ForeignKey("pedidos.id"))

    def __init__(self, nome: str, descricao: str, preco: float, pedido_id: int = None):
        self.nome = nome
        self.descricao = descricao
        self.preco = preco
        self.pedido_id = pedido_id