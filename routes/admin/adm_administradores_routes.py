from fastapi import APIRouter
from fastapi.responses import RedirectResponse
from fastapi import Query
from fastapi.requests import Request
from fastapi import Form
from fastapi.templating import Jinja2Templates
from data.adm.adm_repo import AdmRepo as adm_repo
from data.adm.adm_model import Administrador
from data.usuario.usuario_model import Usuario
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.util.util import get_connection
from data.util.auth_decorator import requer_autenticacao

router = APIRouter(prefix="/admin")
titulo_pagina = "| Administradores"
templates = Jinja2Templates(directory="templates")


def confirmar_usuario(nome_completo: str, email: str):
    nome_completo = nome_completo.strip()
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT id
            FROM usuario
            WHERE (TRIM(nome) || ' ' || TRIM(sobrenome)) = ?
              AND email = ?
        """,
            (nome_completo, email),
        )
        row = cursor.fetchone()
        if row:
            return row["id"]
        return None
    return None


@router.get("/")
@requer_autenticacao(["administrador"])
async def get_root_adm(request: Request, usuario_logado: dict = None):
    response = templates.TemplateResponse("/admin/home_adm.html", {"request": request, "titulo_pagina": titulo_pagina})
    return response


@router.get("/administradores")
@requer_autenticacao(["administrador"])
async def get_administradores(
request: Request, mensagem: str | None = Query(None), tipo_msg: str = Query("info"), usuario_logado: dict = None):
    administradores = adm_repo.get_all()
    response = templates.TemplateResponse(
        "admin/administradores.html",
        {
            "request": request, "titulo_pagina": titulo_pagina,
            "administradores": administradores,
            "mensagem": mensagem,
            "tipo_msg": tipo_msg,
        },
    )
    return response


@router.get("/administradores/inserir")
@requer_autenticacao(["administrador"])
async def get_administradores_inserir(request: Request, usuario_logado: dict = None):
    response = templates.TemplateResponse("/admin/inserir_adm.html", {"request": request, "titulo_pagina": titulo_pagina})
    return response


@router.post("/administradores/inserir")
@requer_autenticacao(["administrador"])
async def post_administradores_inserir(
    request: Request, 
    nome: str = Form(...), 
    email: str = Form(...), 
    usuario_logado: dict = None
):
    adm_id = confirmar_usuario(nome, email)
    if adm_id is not None:
        existing_adm = adm_repo.get_by_id(adm_id)
        if existing_adm:
            # Redireciona com mensagem de warning
            return RedirectResponse(
                url=f"/admin/administradores?mensagem=O usuário já é administrador.&tipo_msg=warning",
                status_code=303
            )

        adm = Administrador(id=adm_id)
        id_inserido = adm_repo.insert(adm.id)

        usuario_adm = usuario_repo.get_by_id(adm_id)
        if usuario_adm is None:
            return RedirectResponse(
                url=f"/admin/administradores?mensagem=Usuário não encontrado.&tipo_msg=danger",
                status_code=303
            )

        update_usuario = usuario_repo.update(Usuario(
            id=adm_id,
            id_cidade=usuario_adm.id_cidade if usuario_adm.id_cidade else None,
            nome=usuario_adm.nome,
            sobrenome=usuario_adm.sobrenome,
            nome_usuario=usuario_adm.nome_usuario,
            senha=usuario_adm.senha,
            email=usuario_adm.email,
            cpf=usuario_adm.cpf if usuario_adm.cpf else None,
            telefone=usuario_adm.telefone if usuario_adm.telefone else None,
            genero=usuario_adm.genero if usuario_adm.genero else None,
            logradouro=usuario_adm.logradouro if usuario_adm.logradouro else None,
            numero=usuario_adm.numero if usuario_adm.numero else None,
            bairro=usuario_adm.bairro if usuario_adm.bairro else None,
            complemento=usuario_adm.complemento if usuario_adm.complemento else None,
            cep=usuario_adm.cep if usuario_adm.cep else None,
            data_nascimento=usuario_adm.data_nascimento if usuario_adm.data_nascimento else None,
            verificado=usuario_adm.verificado if usuario_adm.verificado else None,
            tipo_usuario="administrador",
        ))

        if id_inserido is not None and update_usuario:
            return RedirectResponse(
                url=f"/admin/administradores?mensagem=Administrador cadastrado com sucesso.&tipo_msg=success",
                status_code=303
            )
        else:
            return RedirectResponse(
                url=f"/admin/administradores?mensagem=Erro ao cadastrador administrador.&tipo_msg=danger",
                status_code=303
            )
    else:
        return RedirectResponse(
            url=f"/admin/administradores?mensagem=Ocorreu um erro no cadastro.&tipo_msg=danger",
            status_code=303
        )


@router.post("/administradores/excluir/{id}")
@requer_autenticacao(["administrador"])
async def post_administradores_excluir(request: Request, id: int, usuario_logado: dict = None):
    if adm_repo.delete(id):
        return RedirectResponse(
            url="/admin/administradores?mensagem=Administrador excluído com sucesso.&tipo_msg=success",
            status_code=303
        )
    return RedirectResponse(
        url="/admin/administradores?mensagem=Ocorreu um erro na deleção.&tipo_msg=danger",
        status_code=303
    )
    if adm_repo.delete(id):
       return templates.TemplateResponse("/admin/administradores.html", {
                "request": request, "titulo_pagina": titulo_pagina,
                "mensagem": "Administrador excluído com sucesso.",
                "tipo_msg": "success"
            })
    return templates.TemplateResponse("/admin/administradores.html", {
                "request": request, "titulo_pagina": titulo_pagina,
                "mensagem": "Ocorreu um erro na deleção.",
                "tipo_msg": "danger"
        })
