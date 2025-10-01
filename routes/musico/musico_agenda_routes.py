from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from data.agenda.agenda_repo import AgendaRepo as agenda_repo
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.util.auth_decorator import requer_autenticacao

router = APIRouter(prefix="/musico/minha-agenda")
templates = Jinja2Templates(directory="templates")


@router.get("/")
@requer_autenticacao(["musico"])
async def get_agenda_musico(request: Request, usuario_logado: dict = None):
    agenda = agenda_repo.get_by_id_musico(usuario_logado['id'])
    print(agenda)
    response = templates.TemplateResponse(
        "/musico/agenda.html",
        {
            "request": request, 
            "agenda": agenda
        }
    )
    return response

@router.get("/disponibilidade")
@requer_autenticacao(["musico"])
async def get_disponibilidade_musico(request: Request, usuario_logado: dict = None):
    agenda = agenda_repo.get_by_id_musico(usuario_logado['id'])
    response = templates.TemplateResponse(
        "/musico/gerenciar_disponibilidade.html",
        {
            "request": request, 
            "agenda": agenda
        }
    )
    return response