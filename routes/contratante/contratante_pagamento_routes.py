from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.util.auth_decorator import requer_autenticacao

router = APIRouter(prefix='/contratante/pagamento')
templates = Jinja2Templates(directory="templates")


@router.get("/")
@requer_autenticacao()
async def get_pagamento(request: Request, usuario_logado:dict = None):
    usuario = usuario_repo.get_by_id(usuario_logado['id'])
    response = templates.TemplateResponse(
        "/contratante/realizar_pagamento.html",
        {
            "request": request, 
            "usuario": usuario 
        }
    )
    return response

