from fastapi import APIRouter, Depends, HTTPException, status
from schemas import PedidoSchema, ProdutoSchema
from dependencies import openSession, verify_token
from sqlalchemy.orm import Session
from models import Usuario, Pedido, Produto

orders_router = APIRouter(prefix="/orders", tags=["Pedidos"], dependencies=[Depends(verify_token)])

@orders_router.get("/lista")
async def get_orders(user: Usuario = Depends(verify_token), session: Session = Depends(openSession)):
    """Rota para obter a lista de pedidos"""
    pedidos = session.query(Pedido).all()

    if not user.admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, 
            detail="Acesso Negado. Apenas Administradores Podem Ver a Lista de Pedidos."
        )
    if not pedidos:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Nenhum Pedido Encontrado."
        )
    return pedidos


@orders_router.post("/pedido")
async def pedido(pedido_schema: PedidoSchema, session: Session = Depends(openSession)):
    """ Criar Novo Pedido """
    user = session.query(Usuario).filter(Usuario.id == pedido_schema.userId).first()

    if user:
        pedido = Pedido(pedido_schema.userId)
        session.add(pedido)
        session.commit()
        return {"menssagem":f"pedido criado com sucesso, ID: {pedido.id}"}
    else:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Usuario invalido. Pedido não realizado!")
    
@orders_router.post("/pedido/cancelar/{orderId}")
async def cancelar_pedido(orderId: int, session: Session = Depends(openSession)):
    """ Cancelar Pedidos """
    order = session.query(Pedido).filter(Pedido.id == orderId).first()

    if not order:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Pedido Não Encontrado.")
    order.status = "cancelado"
    session.commit()
    return {
        "mensagem": f"Pedido {orderId} Cancelado Com Sucesso!", 
        "pedido": order
    }

@orders_router.post("/pedido/adionar-produto/{orderId}")
async def adicionar_produto(produto_schema: ProdutoSchema, orderId: int, session: Session = Depends(openSession)):
    """ Adicionar Produto ao Pedido """
    order = session.query(Pedido).filter(Pedido.id == orderId).first()
    produto = Produto(produto_schema.nome, produto_schema.descricao, produto_schema.preco, orderId)

    if not order:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Pedido Não Encontrado.")
    
    session.add(produto)
    order.calcular_preco()
    session.commit()

    return {
        "mensagem": f"Produto Adicionado ao Pedido {orderId} Com Sucesso!", 
        "produto": produto,
        "pedido": order
    }

@orders_router.post("/pedido/remover-produto/{productId}")
async def remover_produto(productId: int, session: Session = Depends(openSession)):
    """ Remover Produto do Pedido """
    produto = session.query(Produto).filter(Produto.id == productId).first()
    order = session.query(Pedido).filter(Pedido.id == produto.pedido_id).first()

    if not produto:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Produto Não Encontrado.")

    session.delete(produto)
    order.calcular_preco()
    session.commit()

    return {
        "mensagem": f"Produto Removido do Pedido {order.id} Com Sucesso!", 
        "produto_id": productId,
        "pedido_id": order.id
    }

