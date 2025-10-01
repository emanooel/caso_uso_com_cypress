from typing import Optional
from fastapi import APIRouter, Query, Request, Depends
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from data.util.auth_decorator import criar_sessao
from data.cidade.cidade_repo import CidadeRepo as cidade_repo
from data.contratante.contratante_repo import ContratanteRepo as contratante_repo
from data.musico.musico_repo import MusicoRepo as musico_repo
from data.util.security import verificar_senha
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from fastapi import Form

router = APIRouter()
templates = Jinja2Templates(directory="templates")


@router.get("/", response_class=HTMLResponse)
async def get_root(request: Request):
    return templates.TemplateResponse(
        "/public/home.html", {"request": request}
    )

@router.get("/verificacao")
async def get_verificacao(request: Request):
    return templates.TemplateResponse(
        "/public/verificacao.html", {"request": request}
    )

@router.get("/sobre")
async def get_sobre(request: Request):
    response = templates.TemplateResponse(
        "/public/sobre.html", {"request": request}
    )
    return response

@router.get("/contatos")
async def get_contatos(request: Request):
    return templates.TemplateResponse(
        "/public/contatos.html", {"request": request}
    )

@router.get("/catalogo")
async def get_pesquisar(request: Request, termo: str = Query(None)):
    if termo:
        musicos = musico_repo.search_paged(termo)
        if musicos:
            usuarios = [usuario_repo.get_by_id(musico.id.id) for musico in musicos]
            response = templates.TemplateResponse(
                "/public/catalogo.html", {"request": request, "usuarios": usuarios, "termo": termo}
            )
            return response
        print("Banana")
        response = templates.TemplateResponse("/public/catalogo.html", {"request": request, "mensagem": "Músico não encontrado"})
        return response
    else:
        return templates.TemplateResponse("/public/catalogo.html", {"request": request})
    
@router.get("/detalhes")
async def get_detalhes(request: Request):
    return templates.TemplateResponse(
        "/public/detalhes_musico.html", {"request": request}
    )

@router.get("/galeria")
async def get_galeria(request: Request):
    return templates.TemplateResponse(
        "/public/galeria.html", {"request": request}
    )


@router.get("/foto")
async def get_foto(request: Request):
    return templates.TemplateResponse(
        "/public/ampliar_foto.html", {"request": request}
    )

@router.get("/esqueci-senha")
async def get_esqueci_senha(request: Request):
    return templates.TemplateResponse(
        "/public/esqueci_senha.html", {"request": request}
    )

@router.post("/esqueci-senha")
async def post_esqueci_senha(request: Request, email: str = Form(...)):
    usuario = usuario_repo.get_by_email(email)
    if not usuario:
        return templates.TemplateResponse(
            "/public/esqueci_senha.html",
            {"request": request, "message": "Se este email estiver cadastrado, enviamos instruções para redefinir a senha."},
        )
