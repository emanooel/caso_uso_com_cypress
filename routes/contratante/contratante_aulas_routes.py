from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates
from data.agendamento.agendamento_repo import AgendamentoRepo as agendamento_repo
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.util.auth_decorator import requer_autenticacao

router = APIRouter(prefix='/contratante/minhas-aulas')
templates = Jinja2Templates(directory="templates")

@router.get("/")
@requer_autenticacao()
async def get_aulas_contratante(request: Request, usuario_logado: dict = None):
    aulas = agendamento_repo.get_by_tipo_servico("Aula")
    response = templates.TemplateResponse(
        "/contratante/ver_aulas.html",
        {
            "request": request, 
            "aulas": aulas
        }
    )
    return response

@router.get("/solicitar-aula")
@requer_autenticacao()
async def get_solicitar_aula_musico(request: Request, usuario_logado: dict = None):
    usuario = usuario_repo.get_by_id(usuario_logado['id'])
    response = templates.TemplateResponse(
        "/contratante/solicitar_aula.html",
        {
            "request": request, 
            "usuario": usuario 
        }
    )
    return response