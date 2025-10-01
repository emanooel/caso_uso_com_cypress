import sqlite3
from typing import List, Optional
from data.cidade.cidade_sql import *
from data.cidade.cidade_model import Cidade
from data.uf.uf_model import Uf
from data.util.util import get_connection

class CidadeRepo:
    @staticmethod
    def create_table():
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_CREATE_TABLE_CIDADE)
                return True
        except Exception as e:
            print(f"Erro ao criar tabela: {e}")
            return False
    
    @staticmethod
    def insert(cidade: Cidade) -> Optional[int]:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_INSERT_CIDADE, (cidade.nome, cidade.id_uf.id))
                return cursor.lastrowid
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao inserir cidade: {e}")
            return None
        
    @staticmethod    
    def get_by_id(id: int) -> Optional[Cidade]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_CIDADE_BY_ID, (id,))
            row = cursor.fetchone() 
            if row:
                return Cidade(id=row['id'], nome=row['nome'], id_uf=Uf(id=row['id_uf'], nome=row['nome_uf'])) 
            return None
        
    @staticmethod    
    def get_all_paged(page_number: int=1, page_size: int=10) -> List[Cidade]:
        limit = page_size
        offset = (page_number - 1) * page_size
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_RANGE_CIDADE, (limit, offset))
            rows = cursor.fetchall()
            if rows:
                return [Cidade(id=row['id'], nome=row['nome'], id_uf=Uf(id=row['id_uf'], nome=row['nome_uf'])) for row in rows]
            return []
        
    @staticmethod    
    def search_paged(termo: str, page_number: int=1, page_size: int=10, ) -> List[Cidade]:
        limit = page_size
        offset = (page_number - 1) * page_size
        termo = f"%{termo}%"
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_RANGE_BUSCA_CIDADE, (termo, limit, offset))
            rows = cursor.fetchall()
            if rows:
                return [Cidade(id=row['id'], nome=row['nome'], id_uf=Uf(id=row['id_uf'], nome=row['nome_uf'])) for row in rows]
            return []
        
    @staticmethod    
    def count() -> int:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_COUNT_CIDADE)
            return cursor.fetchone()[0]
        
    @staticmethod    
    def get_all() -> List[Cidade]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_CIDADE)
            rows = cursor.fetchall()
            if rows:
                return [Cidade(id=row['id'], nome=row['nome'], id_uf=Uf(id=row['id_uf'], nome=row['nome_uf'])) for row in rows]
            return []
    
    @staticmethod
    def update(cidade: Cidade) -> bool:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_UPDATE_CIDADE, (cidade.nome, cidade.id_uf.id, cidade.id))
                return cursor.rowcount > 0
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao inserir cidade: {e}")
            return None
    
    @staticmethod
    def delete(id: int) -> bool:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_DELETE_CIDADE, (id,))
            return cursor.rowcount > 0

