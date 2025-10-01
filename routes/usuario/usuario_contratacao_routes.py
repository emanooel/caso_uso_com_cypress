from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.util.auth_decorator import requer_autenticacao

router = APIRouter()
templates = Jinja2Templates(directory="templates")

@router.get("/solicitar-contratacao")
@requer_autenticacao()
async def get_contratacao_usuario(request: Request, usuario_logado:dict = None):
    usuario = usuario_repo.get_by_id(usuario_logado['id'])
    response = templates.TemplateResponse(
        "/usuario/solicitar_contratacao.html",
        {
            "request": request, 
            "usuario": usuario 
        }
    )
    return response

