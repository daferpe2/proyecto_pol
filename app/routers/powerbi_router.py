import os

from dotenv import load_dotenv
from fastapi import APIRouter, Header, HTTPException, status
from sqlmodel import select

from app.operations.checkroles import require_role
from db import SessionDep
from models import PdpPoligrafistasTabla, RDPAuditoria, Rol, TablaBaseEspF, UserTable

# Usar dotenv para la clave y hacer las vistas en postgersql

load_dotenv()

POWERBI_API_KEY = os.getenv("POWERBI_API_KEY")

router = APIRouter(
    prefix="/api/powerbi",
    tags=["Power BI"]
)


@router.get("/rdp",response_model=list[PdpPoligrafistasTabla])
async def powerbi_rdp(
    session: SessionDep,
    apli_key: str = Header(alias="x-api-key")
):
    if apli_key != POWERBI_API_KEY:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

    
    stmt = (
        select(PdpPoligrafistasTabla)
        .order_by(PdpPoligrafistasTabla.id)
    )

    registros = session.exec(stmt).all()

    return registros


@router.get("/esp")
async def powerbi_esp(
    session: SessionDep,
    apli_key: str = Header(alias="x-api-key")
):
    
    if apli_key != POWERBI_API_KEY:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)


    require_role(roles_permitidos=[Rol.analista,Rol.super_admin])
    stmt = (
        select(TablaBaseEspF)
        .order_by(TablaBaseEspF.id)
    )

    registros = session.exec(stmt).all()

    return registros


@router.get("/auditoria")
async def powerbi_auditoria(
    session: SessionDep,
    apli_key: str = Header(alias="x-api-key")
):
    
    if apli_key != POWERBI_API_KEY:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

    stmt = (
        select(RDPAuditoria)
        .order_by(RDPAuditoria.id)
    )

    registros = session.exec(stmt).all()

    return registros


@router.get("/usuarios")
async def powerbi_auditoria(
    session: SessionDep,
    apli_key: str = Header(alias="x-api-key")
):
    
    if apli_key != POWERBI_API_KEY:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

    stmt = (
        select(UserTable)
        .order_by(UserTable.id)
    )

    registros = session.exec(stmt).all()

    return registros