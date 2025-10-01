from fastapi import APIRouter
from fastapi.responses import RedirectResponse
from fastapi import status
from fastapi import Query
from fastapi.requests import Request
from fastapi import Form
from fastapi.templating import Jinja2Templates
from data.categoria.categoria_repo import CategoriaRepo as categoria_repo
from data.categoria.categoria_model import Categoria
from data.util.auth_decorator import requer_autenticacao

router = APIRouter(prefix="/admin/categorias")
titulo_pagina = "| Categorias"
templates = Jinja2Templates(directory="templates")


@router.get("/")
@requer_autenticacao(["administrador"])
async def get_categorias(
    request: Request,
    mensagem: str | None = Query(None),
    tipo_msg: str = Query("info"),
    usuario_logado: dict = None,
):
    categorias = categoria_repo.get_all()
    response = templates.TemplateResponse(
        "admin/categorias.html",
        {
            "request": request,
            "categorias": categorias,
            "mensagem": mensagem,
            "tipo_msg": tipo_msg,
            "titulo_pagina": titulo_pagina,
        },
    )
    return response


@router.get("/inserir")
@requer_autenticacao(["administrador"])
async def get_inserir_categorias(
    request: Request, mensagem: str = None, usuario_logado: dict = None
):
    response = templates.TemplateResponse(
        "admin/inserir_categoria.html", {"request": request, "mensagem": mensagem, "titulo_pagina": titulo_pagina}
    )
    return response


@router.post("/inserir")
@requer_autenticacao(["administrador"])
async def post_categoria_inserir(
    request: Request,
    nome: str = Form(...),
    descricao: str = Form(...),
    usuario_logado: dict = None,
):
    categoria = Categoria(id=0, nome=nome, descricao=descricao)
    categorias_encontradas = categoria_repo.search_paged(nome)
    if categorias_encontradas:
        return RedirectResponse(
            url=f"/admin/categorias?mensagem=Categoria já cadastrada.&tipo_msg=danger",
            status_code=303
        )
    categoria_id = categoria_repo.insert(categoria)
    if categoria_id:
        return RedirectResponse(
            url=f"/admin/categorias?mensagem=Categoria cadastrada com sucesso.&tipo_msg=success",
            status_code=303
        )


@router.get("/alterar/{id}")
@requer_autenticacao(["administrador"])
async def get_alterar_categorias(
    request: Request,
    id: int,
    mensagem: str = None,
    tipo_msg: str = "info",
    usuario_logado: dict = None,
):
    categoria = categoria_repo.get_by_id(id)
    if categoria:
        return templates.TemplateResponse(
            "admin/alterar_categoria.html",
            {
                "request": request,
                "categoria": categoria,
                "mensagem": mensagem,
                "tipo_msg": tipo_msg,
                "titulo_pagina": titulo_pagina,
            },
        )
    else:
        return templates.TemplateResponse(
            "admin/alterar_categoria.html",
            {
                "request": request,
                "mensagem": "Categoria não encontrada.",
                "tipo_msg": "danger",
                "titulo_pagina": titulo_pagina
            },
        )


@router.post("/alterar/{id}")
@requer_autenticacao(["administrador"])
async def post_categoria_alterar(
    request: Request,
    id: int,
    nome: str = Form(None),
    descricao: str = Form(None),
    usuario_logado: dict = None,
):
    categorias_encontradas = [c for c in categoria_repo.search_paged(nome) if c.id != id]
    if categorias_encontradas:
        # Redireciona para a página GET com mensagem de erro
        return RedirectResponse(
            url=f"/admin/categorias?mensagem=Categoria já cadastrada.&tipo_msg=danger",
            status_code=303
        )
    categoria_existente = categoria_repo.get_by_id(id)
    nome = nome or categoria_existente.nome
    descricao = descricao or categoria_existente.descricao
    categoria = Categoria(id=id, nome=nome, descricao=descricao)
    atualizacao = categoria_repo.update(categoria)
    if atualizacao:
        return RedirectResponse(
            url=f"/admin/categorias?mensagem=Categoria atualizada com sucesso.&tipo_msg=success",
            status_code=303
        )

    return RedirectResponse(
        url=f"/admin/categorias?mensagem=Algo deu errado.&tipo_msg=warning",
        status_code=303
    )


@router.post("/excluir/{id}")
@requer_autenticacao(["administrador"])
async def get_excluir_categorias(
    request: Request, id: int, usuario_logado: dict = None
):
    if categoria_repo.delete(id):
        return RedirectResponse(
            url=f"/admin/categorias?mensagem=Categoria excluída com sucesso.&tipo_msg=success",
            status_code=303
        )
    return RedirectResponse(
        url=f"/admin/categorias?mensagem=Algo deu errado.&tipo_msg=warning",
        status_code=303
    )
