import os
from fastapi import APIRouter, File, Form, Request, UploadFile, status
from pathlib import Path  
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from data.foto.foto_model import Foto
from data.foto.foto_repo import FotoRepo as foto_repo
from data.galeria.galeria_repo import GaleriaRepo as galeria_repo
from data.musico.musico_repo import MusicoRepo as musico_repo
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.util.auth_decorator import requer_autenticacao
from data.util.foto_util import (
    salvar_nova_foto_galeria,
    excluir_foto_galeria
)

router = APIRouter(prefix="/musico/foto")
templates = Jinja2Templates(directory="templates")
BASE_DIR = Path(__file__).resolve().parents[2]

@router.get("/upload/{id}")
@requer_autenticacao(["musico"])
async def get_upload_foto(request: Request, id: int, usuario_logado: dict = None):
    musico = (musico_repo.get_by_id(usuario_logado['id'])).id
    galeria_id_musico = (galeria_repo.get_by_id(id)).id_musico.id.id
    if musico.id == galeria_id_musico :
        response = templates.TemplateResponse(
            "/musico/cadastrar_foto.html",
            {
                "request": request,
                "id_galeria": id
            }
        )
        return response
    else:
        return RedirectResponse(f"/musico/galerias/detalhes/{id}?mensagem=Ocorreu um erro, tente novamente.&tipo_msg=danger", status.HTTP_303_SEE_OTHER)

@router.post("/upload")
@requer_autenticacao(["musico"])
async def post_upload_foto(
    request: Request, 
    usuario_logado: dict = None,
    id_galeria: int = Form(...),
    fotos: list[UploadFile] = File(...),
    descricao: str = Form(...),
):
    sucesso = 0
    for foto in fotos:
        if foto.filename:
            try:
                # Alterar a ordem ainda não implementado: foco principal no bom funcionamento dos uploads
                url = (salvar_nova_foto_galeria(id_galeria, foto.file, como_principal=False))[1]
                nova_foto = Foto(id=0, id_galeria=id_galeria, url=url, descricao=descricao, is_foto_aprovada=False, data_upload=None)
                foto_repo.insert(nova_foto)
                sucesso += 1
            except Exception as e:
                try:
                    caminho_absoluto = BASE_DIR / url.lstrip("/")
                    os.remove(caminho_absoluto)
                    print(e)
                    return RedirectResponse(f"/musico/galerias/detalhes/{id_galeria}?mensagem=Ocorreu um erro ao temtar inserir a foto.&tipo_msg=danger", status.HTTP_303_SEE_OTHER)
                except Exception as e2:
                    print(e2)
                    return RedirectResponse(f"/musico/galerias/detalhes/{id_galeria}?mensagem=Ocorreu um erro.&tipo_msg=danger", status.HTTP_303_SEE_OTHER)

                

    return RedirectResponse(f"/musico/galerias/detalhes/{id_galeria}?mensagem=Foto enviada para a análise.&tipo_msg=warning", status.HTTP_303_SEE_OTHER)

@router.get("/alterar/{id}")
@requer_autenticacao(["musico"])
async def get_alterar_foto(request: Request, id: int, usuario_logado: dict = None):
    foto = foto_repo.get_by_id(id)
    response = templates.TemplateResponse(
        "/musico/alterar_foto.html",
        {
            "request": request,
            "foto":foto
        }
    )
    return response

@router.post("/excluir")
@requer_autenticacao(["musico"])
async def post_excluir_foto(
    request: Request, 
    id_galeria: int = Form(...), 
    id_foto: int = Form(...), 
    url_foto: str = Form(...),
    usuario_logado: dict = None
    ):
    id_usuario = usuario_logado['id']
    galeria = galeria_repo.get_by_id(id_galeria)
    if galeria.id_musico.id.id == id_usuario:
        exclusao_foto = foto_repo.delete(id_foto)
        if exclusao_foto:
            try:
                print(url_foto)
                excluir_foto_galeria(url_foto)
                return RedirectResponse(f"/musico/galerias/detalhes/{galeria.id}?mensagem=Foto excluída com sucesso.&tipo_msg=success", status.HTTP_303_SEE_OTHER)
            except Exception as e:
                return RedirectResponse(f"/musico/foto/{id_foto}?mensagem=Ocorreu um erro a excluir a foto: {e}.&tipo_msg=danger", status.HTTP_303_SEE_OTHER)
        else:
            return RedirectResponse(f"/musico/foto/{id_foto}?mensagem=Ocorreu um erro a excluir a foto.&tipo_msg=danger", status.HTTP_303_SEE_OTHER)
    return RedirectResponse(f"/musico/foto/{id_foto}?mensagem=Você não tem permissão para excluir essa foto.&tipo_msg=danger", status.HTTP_303_SEE_OTHER)

    
@router.get("/{id}")
@requer_autenticacao(["musico"])
async def get_foto_galeria(request: Request, id: int,  usuario_logado: dict = None):
    foto = foto_repo.get_by_id(id)
    response = templates.TemplateResponse(
        "/musico/ampliar_foto.html",
        {
            "request": request, 
            "foto": foto,
            "id_galeria": foto.id_galeria.id
        }
    )
    return response
