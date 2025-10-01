import sqlite3
from typing import List, Optional
from data.contratante.contratante_model import Contratante
from data.contratante.contratante_sql import *
from data.usuario.usuario_model import Usuario
from data.cidade.cidade_model import Cidade
from data.uf.uf_model import Uf
from data.util.util import get_connection


class ContratanteRepo:
    @staticmethod
    def create_table():
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_CREATE_TABLE_CONTRATANTE)
                return True
        except Exception as e:
            print(f"Erro ao criar tabela: {e}")
            return False

    @staticmethod
    def insert(contratante: Contratante) -> Optional[int]:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    SQL_INSERT_CONTRATANTE,
                    (contratante.id, contratante.nota, contratante.numero_contratacoes),
                )
                return cursor.lastrowid
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao inserir contratante: {e}")
            return None

    @staticmethod
    def get_by_id(id: int) -> Optional[Contratante]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_CONTRATANTE_BY_ID, (id,))
            row = cursor.fetchone()
            if row:
                return ContratanteRepo._monta_contratante(row)
            return None

    @staticmethod
    def get_all_paged(page_number: int = 1, page_size: int = 10) -> List[Contratante]:
        limit = page_size
        offset = (page_number - 1) * page_size
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_RANGE_CONTRATANTE, (limit, offset))
            rows = cursor.fetchall()
            if rows:
                return [ContratanteRepo._monta_contratante(row) for row in rows]
            return []

    @staticmethod
    def search_paged(termo: str, page_number: int = 1, page_size: int = 10) -> List[Contratante]:
        limit = page_size
        offset = (page_number - 1) * page_size
        termo = f"%{termo}%"
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_RANGE_BUSCA_CONTRATANTE, (termo,termo, limit, offset))
            rows = cursor.fetchall()
            if rows:
                return [ContratanteRepo._monta_contratante(row) for row in rows]
            return []

    @staticmethod
    def count() -> int:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_COUNT_CONTRATANTE)
            return cursor.fetchone()[0]

    @staticmethod
    def get_all() -> List[Contratante]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_CONTRATANTE)
            rows = cursor.fetchall()
            if rows:
                return [ContratanteRepo._monta_contratante(row) for row in rows]
            return []

    @staticmethod
    def update(contratante: Contratante) -> bool:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    SQL_UPDATE_CONTRATANTE,
                    (
                        contratante.nota,
                        contratante.numero_contratacoes,
                        contratante.id,
                    ),
                )
                return cursor.rowcount > 0
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao atualizar contratante: {e}")
            return False

    @staticmethod
    def delete(id: int) -> bool:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_DELETE_CONTRATANTE, (id,))
            return cursor.rowcount > 0

    @classmethod
    def _monta_contratante(cls, row) -> Contratante:
        usuario = Usuario(
                id=row["id"],
                id_cidade=Cidade(
                    id=row["id_cidade"],
                    nome=row["nome_cidade"],
                    id_uf=Uf(id=row["id_uf"], nome=row["nome_uf"]),
                ),
                nome=row["nome"],
                sobrenome=row["sobrenome"],
                nome_usuario=row["nome_usuario"],
                senha=row["senha"],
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
                tipo_usuario=None,
                data_cadastro=row["data_cadastro"]
            )
        return Contratante(
            id=usuario.id,
            nota=row['nota'],
            numero_contratacoes=row['numero_contratacoes']
        )
