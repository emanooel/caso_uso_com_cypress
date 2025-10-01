from functools import wraps
import re
from typing import Callable, Optional
from fastapi import APIRouter
from fastapi.templating import Jinja2Templates
from validate_docbr import CPF
from email_validator import validate_email, EmailNotValidError
from pydantic import BaseModel, field_validator
from pydantic import ValidationError
from datetime import date

class UserModel(BaseModel):
    data_nascimento: str
    @field_validator("data_nascimento")
    def valida_data(cls, v):
        try:
            dia, mes, ano = map(int, v.split("/"))
            date(ano, mes, dia)
        except Exception:
            raise ValueError("Data inválida")
        return v


def validar_email(email: str) -> bool:
    """
    Valida o email do usuario
    """
    try:
        v = validate_email(email)
        return True
    except EmailNotValidError as e:
        print(str(e))
        return False


def validar_nome_usuario(nome) -> Optional[str]:
    """
    Valida o nome do usuário
    """
    NOMES_USUARIOS_PROIBIDOS = {"admin", "root", "suporte", "usuario", "test"}
    regex = r"^(?![_.])(?!.*[_.]{2})[a-z0-9._]{3,30}(?<![_.])$"

    if not re.match(regex, nome):
        return "O nome de usuário deve ter entre 3 e 20 caracteres, sem espaços ou acentos, e deve conter apenas letras minúsculas, números, ponto e underline."

    if nome.lower() in NOMES_USUARIOS_PROIBIDOS:
        return "Este nome de usuário não é permitido."

    return None

def validar_usuario(
    nome: str,
    sobrenome: str,
    nome_usuario: str,
    email: str,
    cpf: Optional[str] = None,
    data_nascimento: Optional[str] = None,
    telefone: Optional[str] = None,
    genero: Optional[str] = None,
    logradouro: Optional[str] = None,
    cidade: Optional[str] = None,
    numero: Optional[str] = None,
    bairro: Optional[str] = None,
    complemento: Optional[str] = None,
    cep: Optional[str] = None,
    usuarios: list = None,
    cidades: list = None,
    usuario_id: Optional[int] = None
) -> dict:
    """
    Valida os dados do usuário.
    Retorna um dicionário com os erros encontrados.
    """
    errors = dict()
    validador_cpf = CPF() if cpf else None
    validacao_email = validar_email(email=email) if email else None
    validacao_nome_usuario = validar_nome_usuario(nome_usuario)

    # Validação data de nascimento
    if data_nascimento:
        try:
            user_model = UserModel(data_nascimento=data_nascimento)
        except ValidationError as e:
            errors["data_nascimento"] = e.errors()[0]["msg"].replace("Value error, ", "")

    # Validação nomes
    if len(nome) < 2:
        errors["nome"] = "Nome muito curto (Min: 2 caracteres)."
    if len(sobrenome) < 2:
        errors["sobrenome"] = "Sobrenome muito curto (Min: 2 caracteres)."
    if len(nome_usuario) < 3:
        errors["nome_usuario"] = "Nome de usuário muito curto (Min: 3 caracteres)."

    # Verificar duplicados
    if usuarios:
        for u in usuarios:
            if u.id != usuario_id:
                if u.nome_usuario == nome_usuario:
                    errors["nome_usuario"] = "Nome de usuário já cadastrado."
                if u.email == email:
                    errors["email"] = "Esse email já está cadastrado. Tente logar-se com ele."
                if cpf and u.cpf == cpf:
                    errors["cpf"] = "Cpf já cadastrado."

    # Validação campos específicos
    if validacao_nome_usuario:
        errors["nome_usuario"] = validacao_nome_usuario
    if cpf:
        cpf_numeros = re.sub(r"[^0-9]", "", cpf)
        if not validador_cpf.validate(cpf_numeros) or len(cpf_numeros) < 11:
            errors["cpf"] = "Cpf inválido."
    if not validacao_email:
        errors["email"] = "Email inválido."
    if data_nascimento and len(data_nascimento) < 10:
        errors["data_nascimento"] = "Data inválida."
    if cidade and cidades:
        id_cidade = None
        for c in cidades:
            if c.nome == cidade:
                id_cidade = c.id
                break
        if not id_cidade:
            errors["cidade"] = "Cidade não encontrada."

    return errors

def form_data_preserve(func: Callable):
    """
    Decorador que cria um dict `form_data` a partir dos parâmetros do endpoint.
    Útil apenas para cadastro, para preencher novamente o formulário em caso de erro.
    """
    @wraps(func)
    async def wrapper(*args, **kwargs):
        form_data = {
            key: (value or "") for key, value in kwargs.items()  if str(value).isalnum()
        }
        # Adiciona form_data nos kwargs para que a função do endpoint use
        kwargs["form_data"] = form_data
        return await func(*args, **kwargs)
    return wrapper