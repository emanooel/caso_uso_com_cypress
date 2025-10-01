import sqlite3
from typing import List, Optional
from data.galeria.galeria_model import Galeria
from data.galeria.galeria_sql import *
from data.musico.musico_model import Musico
from data.usuario.usuario_model import Usuario
from data.cidade.cidade_model import Cidade
from data.uf.uf_model import Uf
from data.util.util import get_connection

class GaleriaRepo:
    @staticmethod
    def create_table():
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_CREATE_TABLE_GALERIA)
                return True
        except Exception as e:
            print(f"Erro ao criar tabela: {e}")
            return False
    
    @staticmethod
    def insert(galeria: Galeria) -> Optional[int]:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_INSERT_GALERIA, (galeria.id_musico, galeria.nome, galeria.descricao))
                return cursor.lastrowid
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao inserir galeria: {e}")
            return None
        
    @staticmethod    
    def get_by_id(id: int) -> Optional[Galeria]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_GALERIA_BY_ID, (id,))
            row = cursor.fetchone() 
            if row:
                return GaleriaRepo._monta_galeria(row)
            return None
    
    @staticmethod
    def get_by_id_musico(id_musico: int) -> List[Galeria]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_GALERIA_BY_MUSICO, (id_musico, ))
            rows = cursor.fetchall()
            if rows:
                return [GaleriaRepo._monta_galeria(row) for row in rows]
            return []
        
    @staticmethod    
    def get_all_paged(page_number: int=1, page_size: int=10) -> List[Galeria]:
        limit = page_size
        offset = (page_number - 1) * page_size
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_RANGE_GALERIA, (limit, offset))
            rows = cursor.fetchall()
            if rows:
                return [GaleriaRepo._monta_galeria(row) for row in rows]
            return []
        
    @staticmethod    
    def search_paged(termo: str, page_number: int=1, page_size: int=10) -> List[Galeria]:
        limit = page_size
        offset = (page_number - 1) * page_size
        termo = f"%{termo}%"
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_RANGE_BUSCA_GALERIA, (termo, limit, offset))
            rows = cursor.fetchall()
            if rows:
                return [GaleriaRepo._monta_galeria(row) for row in rows]
            return []
        
    @staticmethod    
    def count() -> int:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_COUNT_GALERIA)
            return cursor.fetchone()[0]
        
    @staticmethod     
    def get_all() -> List[Galeria]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_GALERIA)
            rows = cursor.fetchall()
            if rows:
                return [GaleriaRepo._monta_galeria(row) for row in rows]
            return []
    
    @staticmethod    
    def update( galeria: Galeria) -> bool:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_UPDATE_GALERIA, (galeria.id_musico, galeria.nome, galeria.descricao, galeria.id))
            return cursor.rowcount > 0
    
    @staticmethod
    def delete( id: int) -> bool:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_DELETE_GALERIA, (id,))
            return cursor.rowcount > 0
        
    @classmethod
    def _monta_galeria(cls, row) -> Galeria:
        cidade = Cidade(
            id=row['cidade_id'],
            nome=row['nome_cidade'],
            id_uf=Uf(id=row['uf_id'], nome=row['nome_uf'])
        )
        usuario = Usuario(
            id=row['usuario_id'],
            id_cidade=cidade,
            nome=row['nome'],
            sobrenome=row['sobrenome'],  # vindo do SELECT
            nome_usuario=row['nome_usuario'],  # vindo do SELECT
            senha=None,
            email=row['email'],  # vindo do SELECT
            cpf=None,
            telefone=row['telefone'],  # vindo do SELECT
            genero=None,
            logradouro=None,
            numero=None,
            bairro=None,
            complemento=None,
            cep=None,
            data_nascimento=None,
            tipo_usuario=None,
            verificado=None,
            foto_perfil=None,
            foto_banner=None,
            descricao=None,
            data_cadastro=None
        )
        musico = Musico(
            id=usuario,
            experiencia=row['experiencia']  # vindo do SELECT
        )
        return Galeria(
            id=row['id_galeria'],
            id_musico=musico,
            nome=row['nome'],  # vindo do SELECT
            descricao=row['descricao'],
            data_criacao=row['data_criacao']
        )

