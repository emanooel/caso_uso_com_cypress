from fastapi import APIRouter, File, Form, Query, Request, UploadFile, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from data.foto.foto_repo import FotoRepo as foto_repo
from data.galeria.galeria_repo import GaleriaRepo as galeria_repo
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.util.auth_decorator import requer_autenticacao
from data.util.foto_util import obter_path_capa_galeria, salvar_capa_galeria

router = APIRouter(prefix="/musico/galerias")
templates = Jinja2Templates(directory="templates")


@router.get("/")
@requer_autenticacao(["musico"])
async def get_galeria_musico(request: Request,  usuario_logado: dict = None):
    galerias = galeria_repo.get_by_id_musico(usuario_logado['id'])
    foto_capa = obter_path_capa_galeria(id_galeria=1)
    response = templates.TemplateResponse(
        "/musico/galerias.html",
        {
            "request": request, 
            "galerias": galerias,
            "foto_capa": foto_capa
        }
    )
    return response



@router.get("/detalhes/{id}")
@requer_autenticacao(["musico"])
async def get_detalhes_galeria_musico(request: Request, id: int,  usuario_logado: dict = None, mensagem: str | None = Query(None), tipo_msg: str = Query("info")):
    fotos_galeria = foto_repo.get_aprovadas_by_id_galeria(id)
    galeria = galeria_repo.get_by_id(id)
    response = templates.TemplateResponse(
        "/musico/detalhes_galeria.html",
        {
            "request": request, 
            "fotos": fotos_galeria,
            "mensagem": mensagem,
            "tipo_msg": tipo_msg,
            "galeria": galeria
        }
    )
    return response

@router.get("/cadastrar")
@requer_autenticacao(["musico"])
async def get_cadastrar_galeria(request: Request,  usuario_logado: dict = None):
    response = templates.TemplateResponse(
        "/musico/cadastrar_galeria.html",
        {
            "request": request, 
        }
    )
    return response

@router.post("/cadastrar")
@requer_autenticacao(["musico"])
async def post_cadastrar_galeria(
    request: Request, 
    nome: str = Form(...),
    descricao: str = Form(...),
    usuario_logado: dict = None
    ):
    
    pass

@router.post("/alterar-capa/{id}")
@requer_autenticacao(["musico"])
async def post_alterar_capa_galeria(
    request: Request, 
    id: int,
    foto_capa: UploadFile = File(...),
    usuario_logado: dict = None
    ):
    galeria = galeria_repo.get_by_id(id)
    if galeria.id_musico.id.id == usuario_logado['id']:
        capa_salva = salvar_capa_galeria(galeria.id, foto_capa.file)
        if capa_salva:
            return RedirectResponse(f"/musico/galerias/detalhes/{galeria.id}?mensagem=Capa salva com sucesso&tipo_msg=success", status.HTTP_303_SEE_OTHER)
        return RedirectResponse(f"/musico/galerias/detalhes/{galeria.id}?mensagem=Erro ao salvar capa&tipo_msg=danger", status.HTTP_303_SEE_OTHER)
    else:
        return RedirectResponse(f"/musico/galerias/detalhes/{galeria.id}", status.HTTP_303_SEE_OTHER)
    

@router.get("/alterar")
@requer_autenticacao(["musico"])
async def get_alterar_galeria(request: Request,  usuario_logado: dict = None):
    response = templates.TemplateResponse(
        "/musico/alterar_galeria.html",
        {
            "request": request, 
        }
    )
    return response

@router.get("/excluir")
@requer_autenticacao(["musico"])
async def get_excluir_galeria(request: Request,  usuario_logado: dict = None):
    #Fazer com modal, esta rota provavelmente não será utilizada no futuro
    response = templates.TemplateResponse(
        "/musico/excluir_galeria.html",
        {
            "request": request, 
        }
    )
    return response
