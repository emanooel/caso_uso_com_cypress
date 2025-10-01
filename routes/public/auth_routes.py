import re
from typing import Optional
from fastapi import APIRouter, Query, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from data.util.auth_decorator import criar_sessao
from data.util.security import verificar_senha
from data.cidade.cidade_repo import CidadeRepo as cidade_repo
from data.contratante.contratante_repo import ContratanteRepo as contratante_repo
from data.musico.musico_repo import MusicoRepo as musico_repo
from data.uf.uf_repo import UfRepo as uf_repo
from data.usuario.usuario_repo import UsuarioRepo as usuario_repo
from data.usuario.usuario_model import Usuario
from data.musico.musico_model import Musico
from data.contratante.contratante_model import Contratante
from fastapi import Form
from validate_docbr import CPF
from email_validator import validate_email, EmailNotValidError
from data.util.util import get_connection
from pydantic import BaseModel, field_validator
from pydantic import ValidationError
from datetime import date
from fastapi import status
import datetime


from data.util.security import (
    criar_hash_senha,
    verificar_senha,
    gerar_token_redefinicao,
    obter_data_expiracao_token,
    validar_forca_senha,
)
from data.util.auth_decorator import (
    criar_sessao,
    destruir_sessao,
    obter_usuario_logado,
    esta_logado,
)
from data.util.template_util import criar_templates
from data.util.validacao_util import form_data_preserve, validar_usuario


router = APIRouter()
templates = Jinja2Templates(directory="templates")

@router.get("/cadastro")
async def get_cadastro(request: Request):
    if esta_logado(request):
        return RedirectResponse("/", status.HTTP_303_SEE_OTHER)
    form_data = {
        "nome": "",
        "sobrenome": "",
        "nome_usuario": "",
        "email": "",
        "cpf": "",
        "data_nascimento": "",
        "telefone": "",
        "genero": "",
        "logradouro": "",
        "id_cidade": "",
        "numero": "",
        "bairro": "",
        "complemento": "",
        "cep": "",
    }
    uf = uf_repo.get_all()
    return templates.TemplateResponse(
        "/public/cadastro.html",
        {
            "request": request,
            "uf": uf,
            "errors": {},
            "form_data": form_data,
        },
    )


@router.post("/cadastro")
@form_data_preserve
async def post_cadastro(
    request: Request,
    tipo_usuario: str = Form(...),
    nome: str = Form(...),
    sobrenome: str = Form(...),
    nome_usuario: str = Form(...),
    senha: str = Form(...),
    email: str = Form(...),
    cpf: Optional[str] = Form(None),
    telefone: Optional[str] = Form(None),
    genero: Optional[str] = Form(None),
    logradouro: Optional[str] = Form(None),
    cidade: Optional[str] = Form(None),
    numero: Optional[str] = Form(None),
    bairro: Optional[str] = Form(None),
    complemento: Optional[str] = Form(None),
    cep: Optional[str] = Form(None),
    data_nascimento: Optional[str] = Form(None),
    form_data: dict = None
):
    generos = { "1": "Masculino", "2": "Feminino", "3": "Outro", "4": "Prefiro não informar", }
    cidades = cidade_repo.get_all()
    errors = validar_usuario(
        nome, sobrenome, nome_usuario, email, cpf, data_nascimento,
        telefone, genero, logradouro, cidade, numero, bairro,
        complemento, cep,
        usuarios=usuario_repo.get_all(),
        cidades=cidades
    )

    id_cidade = None
    if cidade:
        for c in cidades:
            if c.nome == cidade:
                id_cidade = c.id
                break

    if errors:
        return templates.TemplateResponse(
            "/public/cadastro.html",
            {"request": request, "errors": errors, "form_data": form_data}
        )
    
    try:
        usuario = Usuario(
            id=0,
            nome=nome,
            sobrenome=sobrenome,
            id_cidade=id_cidade if cidade != "" else None,
            nome_usuario=nome_usuario,
            email=email,
            senha=criar_hash_senha(senha),
            genero=None if genero is None or genero == "" else generos[genero],
            telefone=None if telefone == "" else telefone,
            cpf=None if cpf == "" else cpf,
            logradouro=None if logradouro == "" else logradouro,
            numero=None if numero == "" else numero,
            bairro=None if bairro == "" else bairro,
            complemento=None if complemento == "" else complemento,
            cep=None if cep == "" else cep,
            data_nascimento=None if data_nascimento == "" else data_nascimento,
            verificado=False,
            tipo_usuario=tipo_usuario.strip().lower(),
            data_cadastro=datetime.datetime.now(),
        )

        novo_usuario = usuario_repo.insert(usuario)
        print(novo_usuario)
        if novo_usuario:
            if tipo_usuario == "contratante":
                id_contratante = novo_usuario
                novo_contratante = contratante_repo.insert(Contratante(id=id_contratante, nota=None, numero_contratacoes=0))
                if novo_contratante:
                    return templates.TemplateResponse(
                        "/public/login.html", {"request": request, "mensagem": "Cadastro concluído com sucesso! Pronto para login.", "tipo_msg": "success"}
                    )
                else:
                    return templates.TemplateResponse(
                        "/public/cadastro.html", {"request": request, "mensagem": "Algo deu errado. Tente novamente.", "tipo_msg": "danger", "form_data": form_data}
                    )

            elif tipo_usuario == "musico":
                id_musico = novo_usuario
                novo_musico = musico_repo.insert(Musico(id=id_musico, experiencia=None))
                if novo_musico:
                   return templates.TemplateResponse(
                        "/public/login.html", {"request": request, "mensagem": "Cadastro concluído com sucesso! Pronto para login.", "tipo_msg": "success"}
                    )
                else:
                    return templates.TemplateResponse(
                        "/public/cadastro.html", {"request": request, "mensagem": "Algo deu errado. Tente novamente.", "tipo_msg": "danger", "form_data": form_data}
                    )
            else:
                return templates.TemplateResponse(
                        "/public/cadastro.html", {"request": request, "mensagem": f"Algo deu errado. Tente novamente. {e}", "tipo_msg": "danger", "form_data": form_data}
                    )
    except Exception as e:
        return templates.TemplateResponse(
            "/public/cadastro.html", {"request": request, "errors": errors, "mensagem": f"Algo deu errado. Tente novamente. {e}", "tipo_msg": "danger", "form_data": form_data}
        )


@router.get("/login")
async def get_login(request: Request, redirect: str = None):
    if esta_logado(request):
        return RedirectResponse("/", status.HTTP_303_SEE_OTHER)
    return templates.TemplateResponse(
        "/public/login.html", {"request": request, "redirect": redirect}
    )


@router.post("/login")
async def post_login(
    request: Request,
    email: str = Form(...),
    senha: str = Form(...),
    redirect: str = Form(None)
    ):
    usuario = usuario_repo.get_by_email(email)

    if not usuario or not verificar_senha(senha, usuario.senha):
        return templates.TemplateResponse(
            "/public/login.html",
            {"request": request, "erro": "Email ou senha inválidos"},
        )

    usuario_dict = {
        "id": usuario.id,
        "nome": usuario.nome,
        "sobrenome": usuario.sobrenome,
        "email": usuario.email,
        "nome_usuario": usuario.nome_usuario,
        "tipo_usuario": usuario.tipo_usuario,
        "foto_perfil": usuario.foto_perfil,
    }

    criar_sessao(request, usuario_dict)
    if usuario.tipo_usuario == "administrador":
        url_redirect = redirect if redirect else "/admin"
        return RedirectResponse(url_redirect, status.HTTP_303_SEE_OTHER)
    else:
        url_redirect = redirect if redirect else "/"
        return RedirectResponse(url_redirect, status.HTTP_303_SEE_OTHER)
      
@router.get("/logout")
async def logout(request: Request):
    destruir_sessao(request)
    return RedirectResponse("/", status.HTTP_303_SEE_OTHER)
