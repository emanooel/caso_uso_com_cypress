import sqlite3
from typing import List, Optional
from data.servico.servico_model import Servico
from data.servico.servico_sql import *
from data.util.util import get_connection

class ServicoRepo:
    @staticmethod
    def create_table():
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_CREATE_TABLE_SERVICO)
                return True
        except Exception as e:
            print(f"Erro ao criar tabela: {e}")
            return False
    
    @staticmethod
    def insert(servico: Servico) -> Optional[int]:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_INSERT_SERVICO, (servico.nome,))
                return cursor.lastrowid
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao inserir servico: {e}")
            return None
        
    @staticmethod    
    def get_by_id(id: int) -> Optional[Servico]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_SERVICO_BY_ID, (id,))
            row = cursor.fetchone() 
            if row:
                return Servico(id=row['id'], nome=row['nome'])
            return None
    
    @staticmethod    
    def get_all_paged(page_number: int=1, page_size: int=10) -> List[Servico]:
        limit = page_size
        offset = (page_number - 1) * page_size
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_RANGE_SERVICO, (limit, offset))
            rows = cursor.fetchall()
            if rows:
                return [Servico(id=row['id'], nome=row['nome']) for row in rows]
            return []
        
    @staticmethod    
    def search_paged(termo: str, page_number: int=1, page_size: int=10, ) -> List[Servico]:
        limit = page_size
        offset = (page_number - 1) * page_size
        termo = f"%{termo}%"
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_RANGE_BUSCA_SERVICO, (f'%{termo}%', limit, offset))
            rows = cursor.fetchall()
            if rows:
                return [Servico(id=row['id'], nome=row['nome']) for row in rows]
            return []
        
    @staticmethod    
    def count() -> int:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_COUNT_SERVICO)
            return cursor.fetchone()[0]
        
    @staticmethod    
    def get_all() -> List[Servico]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_SERVICO)
            rows = cursor.fetchall()
            if rows:
                return [Servico(id=row['id'], nome=row['nome']) for row in rows]
            return []
    
    @staticmethod
    def update(servico: Servico) -> bool:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_UPDATE_SERVICO, (servico.nome, servico.id))
                return cursor.rowcount > 0
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao inserir servico: {e}")
            return None
    
    @staticmethod
    def delete(id: int) -> bool:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_DELETE_SERVICO, (id,))
                return cursor.rowcount > 0
        except sqlite3.IntegrityError:
            return False