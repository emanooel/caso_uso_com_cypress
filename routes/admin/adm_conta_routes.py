from fastapi import APIRouter
from fastapi.responses import RedirectResponse
from fastapi import status
from fastapi import Query
from fastapi.requests import Request
from fastapi import Form
from fastapi.templating import Jinja2Templates
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.usuario.usuario_model import Usuario
from data.util.auth_decorator import criar_sessao, requer_autenticacao
from data.util.security import criar_hash_senha, validar_forca_senha, verificar_senha

router = APIRouter(prefix="/admin/conta")
titulo_pagina = "| Conta"
templates = Jinja2Templates(directory="templates")


@router.get("/")
@requer_autenticacao(["administrador"])
async def get_conta(request: Request, usuario_logado: dict = None):
    response = templates.TemplateResponse(
        "/admin/conta.html", {"request": request, "usuario": usuario_logado, "titulo_pagina": titulo_pagina}
    )
    return response


@router.post("/alterar")
@requer_autenticacao(["administrador"])
async def post_alterar(
    request: Request,
    nome: str = Form(...),
    sobrenome: str = Form(...),
    nome_usuario: str = Form(...),
    cpf: str = Form(...),
    telefone: str = Form(...),
    email: str = Form(...),
    usuario_logado: dict = None,
):

    usuario = usuario_repo.get_by_id(usuario_logado["id"])

    # Verificar se o email já está em uso por outro usuário
    usuario_existente = usuario_repo.get_by_email(email)
    if usuario_existente and usuario_existente.id != usuario.id:
        return templates.TemplateResponse(
            "dados.html",
            {
                "request": request,
                "usuario": usuario,
                "erro": "Este email já está em uso",
                "titulo_pagina": titulo_pagina
            },
        )
    print(usuario)
    usuario.nome = nome
    usuario.sobrenome = sobrenome
    usuario.cpf = cpf if cpf else None
    usuario.telefone = telefone if telefone else None
    usuario.nome_usuario = nome_usuario
    usuario.email = email
    usuario_repo.update(usuario)
    usuario_dict = {
        "id": usuario.id,
        "nome": usuario.nome,
        "sobrenome": usuario.sobrenome,
        "email": usuario.email,
        "nome_usuario": usuario.nome_usuario,
        "tipo_usuario": usuario.tipo_usuario,
    }
    criar_sessao(request, usuario_dict)

    return RedirectResponse("/admin/conta?sucesso=1", status.HTTP_303_SEE_OTHER)

@router.get("/alterar-senha")
@requer_autenticacao()
async def get_alterar_senha(request: Request, usuario_logado: dict = None):
    return templates.TemplateResponse(
        "/admin/alterar_senha.html",
        {"request": request, "titulo_pagina": titulo_pagina}
    )


@router.post("/alterar-senha")
@requer_autenticacao()
async def post_alterar_senha(
    request: Request,
    senha_atual: str = Form(...),
    senha_nova: str = Form(...),
    confirmar_senha: str = Form(...),
    usuario_logado: dict = None
):
    usuario = usuario_repo.get_by_id(usuario_logado['id'])
    
    if not verificar_senha(senha_atual, usuario.senha):
        return templates.TemplateResponse(
            "/admin/alterar_senha.html",
            {
                "request": request,
                "erro": "Senha atual incorreta",
                "titulo_pagina": titulo_pagina
            }
        )
    
    if senha_nova != confirmar_senha:
        return templates.TemplateResponse(
            "/admin/alterar_senha.html",
            {
                "request": request,
                "erro": "As novas senhas não coincidem",
                "titulo_pagina": titulo_pagina
            }
        )
    
    senha_valida, msg_erro = validar_forca_senha(senha_nova)
    if not senha_valida:
        return templates.TemplateResponse(
            "/admin/alterar_senha.html",
            {
                "request": request,
                "erro": msg_erro,
                "titulo_pagina": titulo_pagina
            }
        )
    
    senha_hash = criar_hash_senha(senha_nova)
    usuario_repo.update_senha(usuario.id, senha_hash)
    
    return templates.TemplateResponse(
        "/admin/alterar_senha.html",
        {
            "request": request,
            "sucesso": "Senha alterada com sucesso!",
            "titulo_pagina": titulo_pagina
        }
    )