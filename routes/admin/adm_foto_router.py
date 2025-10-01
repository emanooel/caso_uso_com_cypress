from fastapi import APIRouter, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from data.foto.foto_repo import FotoRepo as foto_repo
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.util.auth_decorator import requer_autenticacao

router = APIRouter(prefix="/admin/fotos")
titulo_pagina = "| Fotos"
templates = Jinja2Templates(directory="templates")


@router.get("/")
@requer_autenticacao(["administrador"])
async def get_fotos(request: Request, usuario_logado: dict = None, mensagem: str = None, tipo_msg: str = "info"):
    fotos = foto_repo.get_desaprovadas()
    response = templates.TemplateResponse("admin/fotos.html", {
        "request": request, 
        "fotos": fotos,
        "mensagem": mensagem,
        "tipo_msg": tipo_msg,
        "titulo_pagina": titulo_pagina})
    return response

@router.get("/moderar/")
@requer_autenticacao(["administrador"])
async def get_moderar_fotos(
    request: Request, 
    foto: int, 
    musico: int,
    usuario_logado: dict = None):
    
    foto = foto_repo.get_by_id(foto)
    usuario = usuario_repo.get_by_id(musico)
    response = templates.TemplateResponse("admin/moderar_foto.html", {
        "request": request,
        "foto": foto, 
        "usuario": usuario,
        "titulo_pagina": titulo_pagina})
    return response

@router.post("/rejeitar/{id}")
@requer_autenticacao(["administrador"])
async def post_rejeicao_foto(
    request: Request,
    id: int,
    motivo: str = Form(...),
    usuario_logado: dict = None):
    try:
        foto = foto_repo.get_by_id(id)
        foto.is_foto_aprovada = False
        foto_repo.update_aprovacao(foto)
        return RedirectResponse(url="/admin/fotos?mensagem=Foto rejeitada.&tipo_msg=success",status_code=303)
    except:
        return RedirectResponse(url="/admin/fotos?mensagem=Erro ao rejeitar a foto.&tipo_msg=danger",status_code=303)
    
@router.post("/aprovar/{id}")
@requer_autenticacao(["administrador"])
async def post_aprovacao_foto(
    request: Request,
    id: int,
    usuario_logado: dict = None):
    try:
        foto = foto_repo.get_by_id(id)
        foto.is_foto_aprovada = True
        foto_repo.update_aprovacao(foto)
        return RedirectResponse(url="/admin/fotos?mensagem=Foto aprovada.&tipo_msg=success",status_code=303)
    except:
        return RedirectResponse(url="/admin/fotos?mensagem=Erro ao aprovar foto.&tipo_msg=danger",status_code=303)