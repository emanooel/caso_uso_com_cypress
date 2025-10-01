from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from data.categoria.categoria_repo import CategoriaRepo as categoria_repo
from data.categoria_musico.cm_repo import CategoriaMusicoRepo as cm_repo
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.util.auth_decorator import requer_autenticacao

router = APIRouter(prefix="/musico/categorias")
templates = Jinja2Templates(directory="templates")


@router.get("/")
@requer_autenticacao(["musico"])
async def get_categorias_musico(request: Request, usuario_logado: dict = None):
    categorias_musico = cm_repo.get_by_id_musico(usuario_logado['id'])
    response = templates.TemplateResponse(
        "/musico/categorias.html",
        {
            "request": request, 
            "categorias": categorias_musico
        }
    )
    return response

@router.get("/atribuir")
@requer_autenticacao(["musico"])
async def get_atribuir_categorias(request: Request, usuario_logado: dict = None):
    categorias = categoria_repo.get_all()
    response = templates.TemplateResponse(
        "/musico/atribuir_categoria.html",
        {
            "request": request, 
            "categorias": categorias
        }
    )
    return response


@router.get("/remover")
@requer_autenticacao(["musico"])
async def get_remover_categorias(request: Request, usuario_logado: dict = None):
    categorias = categoria_repo.get_all()
    response = templates.TemplateResponse(
        "/musico/remover_categoria.html",
        {
            "request": request, 
            "categorias": categorias
        }
    )
    return response


