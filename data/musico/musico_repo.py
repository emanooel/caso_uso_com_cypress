import sqlite3
from typing import List, Optional
from data.cidade.cidade_model import Cidade
from data.musico.musico_sql import *
from data.musico.musico_model import Musico
from data.uf.uf_model import Uf
from data.usuario.usuario_model import Usuario
from data.util.util import get_connection

class MusicoRepo:
    @staticmethod
    def create_table():
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_CREATE_TABLE_MUSICO)
                return True
        except Exception as e:
            print(f"Erro ao criar tabela: {e}")
            return False
    
    @staticmethod
    def insert(musico: Musico) -> Optional[int]:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_INSERT_MUSICO, (musico.id, musico.experiencia))
                return cursor.lastrowid
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao inserir musico: {e}")
            return None
    
    @staticmethod
    def get_by_id(id: int) -> Optional[Musico]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_MUSICO_BY_ID, (id,))
            row = cursor.fetchone()
            if row:
                return MusicoRepo._monta_musico(row)
            return None
        
    @staticmethod    
    def get_all_paged(page_number: int=1, page_size: int=10) -> List[Musico]:
        limit = page_size
        offset = (page_number - 1) * page_size
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_RANGE_MUSICO, (limit, offset))
            rows = cursor.fetchall()
            if rows:
                return [MusicoRepo._monta_musico(row) for row in rows]
            return []
        
    @staticmethod    
    def search_paged(termo: str, page_number: int=1, page_size: int=10) -> List[Musico]:
        limit = page_size
        offset = (page_number - 1) * page_size
        termo = f"%{termo}%"
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_RANGE_BUSCA_MUSICO, (termo, termo, termo, limit, offset))
            rows = cursor.fetchall()
            if rows:
                return [MusicoRepo._monta_musico(row) for row in rows]
            return []
        
    @staticmethod    
    def count() -> int:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_COUNT_MUSICO)
            return cursor.fetchone()[0]
        
    @staticmethod    
    def get_all() -> List[Musico]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_MUSICO)
            rows = cursor.fetchall()
            if rows:
                return [MusicoRepo._monta_musico(row) for row in rows]
            return []
    
    @staticmethod
    def update(musico: Musico) -> bool:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_UPDATE_MUSICO, (musico.experiencia, musico.id))
                return cursor.rowcount > 0
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao atualizar musico: {e}")
            return None
    
    @staticmethod
    def delete(id: int) -> bool:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_DELETE_MUSICO, (id,))
            return cursor.rowcount > 0

    @classmethod
    def _monta_musico(cls, row) -> Musico:
        cidade = Cidade(
                    id=row['cidade_id'],
                    nome=row['nome_cidade'],
                    id_uf=Uf(id=row['uf_id'], nome=row['nome_uf'])
                )
        usuario = Usuario(
                    id=row['id'],
                    id_cidade=cidade,
                    nome=row['nome'],
                    sobrenome=row['sobrenome'],
                    nome_usuario=row['nome_usuario'],
                    senha=row['senha'],
                    email=row['email'],
                    cpf=row['cpf'],
                    telefone=row['telefone'],
                    genero=row['genero'],
                    logradouro=row['logradouro'],
                    numero=row['numero'],
                    bairro=row['bairro'],
                    complemento=row['complemento'],
                    cep=row['cep'],
                    data_nascimento=row['data_nascimento'],
                    verificado=row['verificado'],
                    tipo_usuario=row['tipo_usuario'],
                    data_cadastro=row["data_cadastro"]
                )
        return Musico(id=usuario, experiencia=row['experiencia'])