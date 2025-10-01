from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.util.auth_decorator import requer_autenticacao

router = APIRouter(prefix='/contratante/minhas-contratacoes')
templates = Jinja2Templates(directory="templates")


@router.get("/")
@requer_autenticacao()
async def get_contratacoes(request: Request, usuario_logado:dict = None):
    usuario = usuario_repo.get_by_id(usuario_logado['id'])
    response = templates.TemplateResponse(
        "/contratante/minhas_contratacoes.html",
        {
            "request": request, 
            "usuario": usuario 
        }
    )
    return response


@router.get("/solicitacoes")
@requer_autenticacao()
async def get_solicitacoes_contratacoes(request: Request, usuario_logado:dict = None):
    usuario = usuario_repo.get_by_id(usuario_logado['id'])
    response = templates.TemplateResponse(
        "/contratante/solicitacoes_contratacao.html",
        {
            "request": request, 
            "usuario": usuario 
        }
    )
    return response

@router.get("/solicitacoes/cancelar")
@requer_autenticacao()
async def get_cancelar_solicitacoes(request: Request, usuario_logado:dict = None):
    usuario = usuario_repo.get_by_id(usuario_logado['id'])
    response = templates.TemplateResponse(
        "/contratante/cancelar_solicitacao.html",
        {
            "request": request, 
            "usuario": usuario 
        }
    )
    return response

@router.get("/solicitacoes/detalhes")
@requer_autenticacao()
async def get_detalhes_solicitacoes(request: Request, usuario_logado:dict = None):
    usuario = usuario_repo.get_by_id(usuario_logado['id'])
    response = templates.TemplateResponse(
        "/contratante/detalhes_solicitacao.html",
        {
            "request": request, 
            "usuario": usuario 
        }
    )
    return response
