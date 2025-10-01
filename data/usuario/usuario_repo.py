import sqlite3
from typing import List, Optional
from data.uf.uf_model import Uf
from data.usuario.usuario_sql import *
from data.usuario.usuario_model import Usuario
from data.cidade.cidade_model import Cidade
from data.util.util import get_connection


class UsuarioRepo:
    @staticmethod
    def create_table():
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_CREATE_TABLE_USUARIO)
                return True
        except Exception as e:
            print(f"Erro ao criar tabela: {e}")
            return False

    @staticmethod
    def insert(usuario: Usuario) -> Optional[int]:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    SQL_INSERT_USUARIO,
                    (
                        usuario.id_cidade,
                        usuario.nome,
                        usuario.sobrenome,
                        usuario.nome_usuario,
                        usuario.senha,
                        usuario.email,
                        usuario.cpf,
                        usuario.telefone,
                        usuario.genero,
                        usuario.logradouro,
                        usuario.numero,
                        usuario.bairro,
                        usuario.complemento,
                        usuario.cep,
                        usuario.data_nascimento,
                        usuario.tipo_usuario,
                        usuario.foto_perfil,
                        usuario.foto_banner,
                        usuario.descricao,
                        usuario.verificado
                    ),
                )
                return cursor.lastrowid
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao inserir usuario: {e}")
            return None

    @staticmethod
    def get_by_id(id: int) -> Optional[Usuario]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_USUARIO_BY_ID, (id,))
            row = cursor.fetchone()
            if row:
                return UsuarioRepo._monta_usuario(row)
            return None

    @staticmethod
    def get_by_email(email: str):
        with get_connection() as db:
            cursor = db.cursor()
            cursor.execute(SQL_GET_DADOS_POR_EMAIL, (email,))
            row = cursor.fetchone()
            if row:
                return UsuarioRepo._monta_usuario(row, senha=row['senha'])
            return None

    @staticmethod
    def get_senha_by_email(email: str) -> Optional[str]:
        with get_connection() as db:
            cursor = db.cursor()
            cursor.execute(SQL_GET_SENHA_POR_EMAIL, (email,))
            dados = cursor.fetchone()
            if dados is None:
                return None
            return dados["senha"]

    @staticmethod
    def get_by_token(token: str) -> Optional[Usuario]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_BY_TOKEN, (token,))
            row = cursor.fetchone()
            if row:
                return Usuario(
                    id=row['id'],
                    id_cidade=None,
                    nome=None,
                    sobrenome=None,
                    nome_usuario=None,
                    senha=None,
                    email=row['email'],
                    cpf=None,
                    telefone=None,
                    genero=None,
                    logradouro=None,
                    numero=None,
                    bairro=None,
                    complemento=None,
                    cep=None,
                    data_nascimento=None,
                    tipo_usuario=None,
                    data_cadastro=row['data_cadastro']
                )
            return None
        
    @staticmethod
    def get_all() -> List[Usuario]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_USUARIO)
            rows = cursor.fetchall()
            if rows:
                return [UsuarioRepo._monta_usuario(row) for row in rows]
            return []
        
    @staticmethod
    def get_all_paged(page_number: int = 1, page_size: int = 10) -> List[Usuario]:
        limit = page_size
        offset = (page_number - 1) * page_size
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_RANGE_USUARIO, (limit, offset))
            rows = cursor.fetchall()
            if rows:
                return [UsuarioRepo._monta_usuario(row) for row in rows]
            return []

    
    @staticmethod
    def get_senha_by_email(email: str) -> Optional[str]:
        with get_connection() as db:
            cursor = db.cursor()
            cursor.execute(SQL_GET_SENHA_POR_EMAIL, (email,))
            dados = cursor.fetchone()
            if dados is None:
                return None
            return dados["senha"]
        
    @staticmethod
    def get_by_nome_usuario(nome_usuario: str) -> Optional[Usuario]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_USUARIO_BY_NOMEUSUARIO, (nome_usuario,))
            row = cursor.fetchone()
            if row:
                return UsuarioRepo._monta_usuario(row)
            return None
        
    @staticmethod
    def get_by_tipo_usuario(tipo_usuario: str) -> Optional[Usuario]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_USUARIO_BY_TIPO, (tipo_usuario,))
            rows = cursor.fetchall()
            if rows:
                return [UsuarioRepo._monta_usuario(row) for row in rows]
            return []

    @staticmethod
    def update_token(email: str, token: str, expiracao: str) -> bool:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_UPDATE_TOKEN, (token, expiracao, email))
                return cursor.rowcount > 0
        except Exception as e:
            print(f"Erro ao atualizar token: {e}")
            return False

    @staticmethod
    def update_senha(id: int, nova_senha: str) -> bool:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_UPDATE_SENHA, (nova_senha, id))
                return cursor.rowcount > 0
        except Exception as e:
            print(f"Erro ao atualizar senha: {e}")
            return False

    @staticmethod
    def clear_token(id: int) -> bool:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_CLEAR_TOKEN, (id,))
                return cursor.rowcount > 0
        except Exception as e:
            print(f"Erro ao limpar token: {e}")
            return False

    @staticmethod
    def search_paged_nome(termo: str, page_number: int = 1, page_size: int = 10) -> List[Usuario]:
        limit = page_size
        offset = (page_number - 1) * page_size
        termo = f"%{termo}%"
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                SQL_SELECT_RANGE_BUSCA_USUARIO_NOME, (termo, termo, limit, offset)
            )
            rows = cursor.fetchall()
            if rows:
                return [UsuarioRepo._monta_usuario(row) for row in rows]
            return []

    @staticmethod
    def search_paged_nomecompleto(
        termo: str, page_number: int = 1, page_size: int = 10
    ) -> List[Usuario]:
        limit = page_size
        offset = (page_number - 1) * page_size
        termos = termo.strip().split(maxsplit=1)
        nome_term = f"%{termos[0]}%"
        sobrenome_term = f"%{termos[1]}%" if len(termos) > 1 else "%"

        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                SQL_SELECT_RANGE_BUSCA_USUARIO_NOMECOMPLETO,
                (nome_term, sobrenome_term, limit, offset),
            )
            rows = cursor.fetchall()
            if rows:
                return [UsuarioRepo._monta_usuario(row) for row in rows]
            return []

    @staticmethod
    def search_paged_email(
        termo: str, page_number: int = 1, page_size: int = 10
    ) -> List[Usuario]:
        limit = page_size
        offset = (page_number - 1) * page_size
        termo = f"%{termo}%"
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                SQL_SELECT_RANGE_BUSCA_USUARIO_EMAIL, (f"%{termo}%", limit, offset)
            )
            rows = cursor.fetchall()
            if rows:
                return [UsuarioRepo._monta_usuario(row) for row in rows]
            return []

    @staticmethod
    def count() -> int:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_COUNT_USUARIO)
            return cursor.fetchone()[0]

    @staticmethod
    def update_foto_perfil(id:int, path: str) -> bool:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_UPDATE_FOTO_PERFIL, (path, id))
                return cursor.rowcount > 0
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao atualizar foto: {e}")
            return None
        
    @staticmethod
    def update_foto_banner(id:int, path: str) -> bool:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_UPDATE_FOTO_BANNER, (path, id))
                return cursor.rowcount > 0
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao atualizar foto: {e}")
            return None

    @staticmethod
    def update(usuario: Usuario) -> bool:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    SQL_UPDATE_USUARIO,
                    (
                        usuario.id_cidade,
                        usuario.nome,
                        usuario.sobrenome,
                        usuario.nome_usuario,
                        usuario.email,
                        usuario.cpf,
                        usuario.telefone,
                        usuario.genero,
                        usuario.logradouro,
                        usuario.numero,
                        usuario.bairro,
                        usuario.complemento,
                        usuario.cep,
                        usuario.data_nascimento,
                        usuario.tipo_usuario,
                        usuario.foto_perfil,
                        usuario.foto_banner,
                        usuario.descricao,
                        usuario.verificado,
                        usuario.id,
                    ),
                )
                return cursor.rowcount > 0
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao atualizar usuario: {e}")
            return None

    @staticmethod
    def delete(id: int) -> bool:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_DELETE_USUARIO, (id,))
            return cursor.rowcount > 0

    @classmethod
    def _monta_usuario(cls, row, senha=None) -> Usuario:
        uf = Uf(id=row['id_uf'], nome=row['nome_uf'], sigla=row['sigla_uf'])
        cidade = Cidade(id=row["id_cidade"], nome=row["nome_cidade"], id_uf=uf)
        return Usuario(
            id=row["id"],
            id_cidade=cidade,
            nome=row["nome"],
            sobrenome=row["sobrenome"],
            nome_usuario=row["nome_usuario"],
            senha=senha,
            email=row["email"],
            cpf=row["cpf"],
            telefone=row["telefone"],
            genero=row["genero"],
            logradouro=row["logradouro"],
            numero=row["numero"],
            bairro=row["bairro"],
            complemento=row["complemento"],
            cep=row["cep"],
            data_nascimento=row["data_nascimento"],
            verificado=row["verificado"],
            tipo_usuario=row["tipo_usuario"],
            foto_perfil=row["foto_perfil"],
            foto_banner=row["foto_banner"],
            descricao=row["descricao"],
            data_cadastro=row["data_cadastro"]
        )
