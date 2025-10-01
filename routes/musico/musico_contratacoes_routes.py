from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from data.agendamento.agendamento_repo import AgendamentoRepo as agendamento_repo
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.util.auth_decorator import requer_autenticacao

router = APIRouter(prefix="/musico/contratacoes")
templates = Jinja2Templates(directory="templates")


@router.get("/")
@requer_autenticacao(["musico"])
async def get_contratacao_musico(request: Request,  usuario_logado: dict = None):
    agendamentos = agendamento_repo.get_by_id_musico(usuario_logado['id'])
    if agendamentos:
        agendamentos = [contratacao for contratacao in agendamentos if contratacao.aprovado]
    response = templates.TemplateResponse(
        "/musico/minhas_contratacoes.html",
        {
            "request": request, 
            "contratacoes": agendamentos
        }
    )
    return response

@router.get("/solicitacoes")
@requer_autenticacao(["musico"])
async def get_solicitacoes_musico(request: Request, usuario_logado: dict = None):
    solicitacoes = agendamento_repo.get_by_id_musico(usuario_logado['id'])
    if solicitacoes:
        solicitacoes = [contratacao for contratacao in solicitacoes if not contratacao.aprovado]
    response = templates.TemplateResponse(
        "/musico/solicitacoes_contratacao.html",
        {
            "request": request, 
            "solicitacoes": solicitacoes
        }
    )
    return response

@router.get("/solicitacoes/gerenciar")
@requer_autenticacao(["musico"])
# TODO
async def get_gerenciar_solicitacoes_musico(request: Request, usuario_logado: dict = None):
    solicitacoes = agendamento_repo.get_by_id_musico(usuario_logado['id'])
    if solicitacoes:
        solicitacoes = [contratacao for contratacao in solicitacoes if not contratacao.aprovado]
    response = templates.TemplateResponse(
        "/musico/gerenciar_solicitacao.html",
        {
            "request": request, 
            "solicitacoes": solicitacoes
        }
    )
    return response


