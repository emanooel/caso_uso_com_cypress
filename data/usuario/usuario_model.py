from dataclasses import dataclass

@dataclass
class Usuario:
    id: int
    nome: str
    sobrenome: str
    nome_usuario: str
    senha: str
    email: str
    id_cidade: int = None
    cpf: str = None
    telefone: str = None
    genero: str = None
    logradouro: str = None
    numero: int = None
    bairro: str = None
    complemento: str = None
    cep: str = None
    data_nascimento: str = None
    tipo_usuario: str = None
    foto_perfil: str = None
    foto_banner: str = None
    descricao: str = None
    verificado: bool = False
    token_redefinicao: str = None
    token_expiracao: str = None
    data_cadastro: str = None
