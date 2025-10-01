from fastapi import APIRouter
from fastapi.responses import RedirectResponse
from fastapi import status
from fastapi import Query
from fastapi.requests import Request
from fastapi import Form
from fastapi.templating import Jinja2Templates
from data.categoria.categoria_repo import CategoriaRepo as categoria_repo
from data.categoria.categoria_model import Categoria
from data.servico.servico_repo import ServicoRepo as servico_repo
from data.servico.servico_model import Servico
from data.util.auth_decorator import requer_autenticacao

router = APIRouter(prefix="/admin/servicos")
titulo_pagina = "| Serviços"
templates = Jinja2Templates(directory="templates")


@router.get("/")
@requer_autenticacao(["administrador"])
async def get_servicos(
    request: Request,
    mensagem: str | None = Query(None),
    tipo_msg: str = Query("info"),
    usuario_logado: dict = None,
):
    servicos = servico_repo.get_all()
    response = templates.TemplateResponse(
        "admin/servicos.html",
        {
            "request": request,
            "servicos": servicos,
            "mensagem": mensagem,
            "tipo_msg": tipo_msg,
            "titulo_pagina": titulo_pagina,
        },
    )
    return response


@router.get("/inserir")
@requer_autenticacao(["administrador"])
async def get_inserir_servico(
    request: Request, mensagem: str = None, usuario_logado: dict = None
):
    response = templates.TemplateResponse(
        "admin/inserir_servico.html",
        {"request": request, "mensagem": mensagem, "titulo_pagina": titulo_pagina},
    )
    return response


@router.post("/inserir")
@requer_autenticacao(["administrador"])
async def post_inserir_servico(
    request: Request,
    nome: str = Form(...),
    usuario_logado: dict = None,
):
    servicos_encontrados = servico_repo.search_paged(nome)
    if servicos_encontrados:
        return RedirectResponse(
            url=f"/admin/servicos?mensagem=Serviço já cadastrado.&tipo_msg=danger",
            status_code=303,
        )
    servico = Servico(id=0, nome=nome)
    servico_id = servico_repo.insert(servico)
    if servico_id:
        return RedirectResponse(
            url=f"/admin/servicos?mensagem=Serviço cadastrado com sucesso.&tipo_msg=success",
            status_code=303,
        )
    return RedirectResponse(
        url=f"/admin/servicos?mensagem=Erro ao inserir serviço.&tipo_msg=danger",
        status_code=303,
    )


@router.get("/alterar/{id}")
@requer_autenticacao(["administrador"])
async def get_alterar_servico(
    request: Request,
    id: int,
    mensagem: str = None,
    tipo_msg: str = "info",
    usuario_logado: dict = None,
):
    servico = servico_repo.get_by_id(id)
    if servico:
        return templates.TemplateResponse(
            "admin/alterar_servico.html",
            {
                "request": request,
                "servico": servico,
                "mensagem": mensagem,
                "tipo_msg": tipo_msg,
                "titulo_pagina": titulo_pagina,
            },
        )
    else:
        return RedirectResponse(
            url=f"/admin/servicos?mensagem=Serviço não encontrado.&tipo_msg=danger",
            status_code=303,
        )


@router.post("/alterar/{id}")
@requer_autenticacao(["administrador"])
async def post_alterar_servico(
    request: Request, id: int, nome: str = Form(...), usuario_logado: dict = None
):
    servicos_encontrados = servico_repo.search_paged(nome)
    if servicos_encontrados:
        return RedirectResponse(
            url=f"/admin/servicos?mensagem=Nome de serviço já cadastrado.&tipo_msg=danger",
            status_code=303,
        )
    servico = Servico(id=id, nome=nome)
    atualizacao = servico_repo.update(servico)
    if atualizacao:
        return RedirectResponse(
            url=f"/admin/servicos?mensagem=Serviço alterado com sucesso.&tipo_msg=success",
            status_code=303,
        )

    return RedirectResponse(
        url=f"/admin/servicos?mensagem=Erro ao alterar serviço.&tipo_msg=danger",
        status_code=303,
    )


@router.post("/excluir/{id}")
@requer_autenticacao(["administrador"])
async def post_excluir_servico(request: Request, id: int, usuario_logado: dict = None):
    if servico_repo.delete(id):
        return RedirectResponse(
            url=f"/admin/servicos?mensagem=Serviço excluído com sucesso.&tipo_msg=success",
            status_code=303,
        )
    return RedirectResponse(
        url=f"/admin/servicos?mensagem=Não é possível excluir: serviço vinculado a outra tabela.&tipo_msg=danger",
        status_code=303,
    )