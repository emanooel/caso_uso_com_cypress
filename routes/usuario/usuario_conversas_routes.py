from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.util.auth_decorator import requer_autenticacao

router = APIRouter(prefix="/conversas")
templates = Jinja2Templates(directory="templates")

@router.get("/")
@requer_autenticacao()
async def get_conversas_usuario(request: Request, usuario_logado: dict = None):
    usuario = usuario_repo.get_by_id(usuario_logado['id'])
    response = templates.TemplateResponse(
        "/usuario/conversas.html",
        {
            "request": request, 
            "usuario": usuario 
        }
    )
    return response

@router.get("/detalhes")
@requer_autenticacao()
async def get_detalhes_conversa_usuario(request: Request, usuario_logado: dict = None):
    usuario = usuario_repo.get_by_id(usuario_logado['id'])
    response = templates.TemplateResponse(
        "/usuario/detalhes_conversa.html",
        {
            "request": request, 
            "usuario": usuario 
        }
    )
    return response