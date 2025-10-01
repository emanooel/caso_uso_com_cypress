import sqlite3
from typing import List, Optional
from data.adm.adm_sql import *
from data.adm.adm_model import Administrador
from data.usuario.usuario_model import Usuario
from data.util.util import get_connection

class AdmRepo:
    @staticmethod
    def create_table():
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_CREATE_TABLE_ADMINISTRADOR)
                return True
        except Exception as e:
            print(f"Erro ao criar tabela: {e}")
            return False
    
    @staticmethod
    def insert(id: int) -> Optional[int]:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_INSERT_ADMINISTRADOR, (id,))
                return id
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao inserir adm: {e}")
            return None
        
    @staticmethod   
    def get_by_id(id: int) -> Optional[Administrador]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_ADMINISTRADOR_BY_ID, (id,))
            row = cursor.fetchone() 
            if row:
                return Administrador(id=row['id'])
            return None
        
    @staticmethod    
    def get_all() -> List[Administrador]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_ADMINISTRADOR)
            rows = cursor.fetchall()
            if rows:
                return [
                {"id": row["id"], "nome": row["nome_administrador"], "email": row["email_administrador"]}
                for row in rows
                ]
            return []
            
    @staticmethod
    def count() -> int:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_COUNT_ADMINISTRADOR)
            return cursor.fetchone()[0]
    
    @staticmethod
    def delete(id: int) -> bool:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_DELETE_ADMINISTRADOR, (id,))
            return cursor.rowcount > 0