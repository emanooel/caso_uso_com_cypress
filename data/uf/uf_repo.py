import sqlite3
from typing import List, Optional
from data.uf.uf_sql import *
from data.uf.uf_model import Uf
from data.util.util import get_connection

class UfRepo:
    @staticmethod
    def create_table():
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_CREATE_TABLE_UF)
                return True
        except Exception as e:
            print(f"Erro ao criar tabela: {e}")
            return False
    
    @staticmethod
    def insert(uf: Uf) -> Optional[int]:
        try: 
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_INSERT_UF, (uf.nome,))
                return cursor.lastrowid
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao inserir UF: {e}")
            return None
        
    @staticmethod    
    def get_by_id(id: int) -> Optional[Uf]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_UF_BY_ID, (id,))
            row = cursor.fetchone()
            if row:
                return Uf(id=row['id'], nome=row['nome'], sigla=row['sigla'])
            return None
        
    @staticmethod    
    def count() -> int:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_COUNT_UF)
            return cursor.fetchone()[0]
        
    @staticmethod    
    def get_all() -> List[Uf]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_UF)
            rows = cursor.fetchall()
            if rows:
                return [Uf(id=row['id'], nome=row['nome'], sigla=row['sigla']) for row in rows]
            return []
        
    @staticmethod    
    def get_by_name(nome: str) -> Optional[Uf]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_UF_BY_NAME, (nome,))
            row = cursor.fetchone()
            if row:
                return Uf(id=row['id'], nome=row['nome'], sigla=row['sigla'])
            return None
    
    @staticmethod
    def update(uf: Uf) -> bool:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_UPDATE_UF, (uf.nome, uf.id))
                return cursor.rowcount > 0
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao atualizar UF: {e}")
            return None
      
    @staticmethod    
    def delete(id: int) -> bool:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_DELETE_UF, (id,))
            return cursor.rowcount > 0