import sqlite3
from typing import List, Optional
from data.categoria.categoria_model import Categoria
from data.categoria_musico.cm_sql import *
from data.musico.musico_model import Musico
from data.usuario.usuario_model import Usuario
from data.cidade.cidade_model import Cidade
from data.uf.uf_model import Uf
from data.categoria_musico.cm_model import CategoriaMusico
from data.util.util import get_connection

class CategoriaMusicoRepo:
    @staticmethod
    def create_table():
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_CREATE_TABLE_CATEGORIA_MUSICO)
                return True
        except Exception as e:
            print(f"Erro ao criar tabela: {e}")
            return False
    
    @staticmethod
    def insert(cm: CategoriaMusico) -> Optional[int]:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_INSERT_CATEGORIA_MUSICO, (cm.id_categoria, cm.id_musico))
                return cursor.lastrowid
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao inserir cm: {e}")
            return None
        
    @staticmethod    
    def get_by_id(id_categoria_musico: int) -> Optional[CategoriaMusico]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_CATEGORIA_MUSICO_BY_ID, (id_categoria_musico,))
            row = cursor.fetchone() 
            if row:
                return CategoriaMusicoRepo._monta_categoria_musico(row)
            return None
        
    @staticmethod    
    def get_by_id_musico(id_musico: int) -> Optional[CategoriaMusico]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_CATEGORIA_MUSICO_BY_MUSICO, (id_musico,))
            rows = cursor.fetchall() 
            if rows:
                return [CategoriaMusicoRepo._monta_categoria_musico(row) for row in rows]
            return []
        
    @staticmethod    
    def get_all_paged(page_number: int=1, page_size: int=10) -> List[CategoriaMusico]:
        limit = page_size
        offset = (page_number - 1) * page_size
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_RANGE_CATEGORIA_MUSICO, (limit, offset))
            rows = cursor.fetchall()
            if rows:
                return [CategoriaMusicoRepo._monta_categoria_musico(row) for row in rows]
            return []
        
    @staticmethod    
    def search_paged(termo: str, page_number: int=1, page_size: int=10) -> List[CategoriaMusico]:
        limit = page_size
        offset = (page_number - 1) * page_size
        termo = f"%{termo}%"
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_RANGE_BUSCA_CATEGORIA_MUSICO, (termo, limit, offset))
            rows = cursor.fetchall()
            if rows:
                return [CategoriaMusicoRepo._monta_categoria_musico(row) for row in rows]
            return []
        
    @staticmethod    
    def count() -> int:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_COUNT_CATEGORIA_MUSICO)
            return cursor.fetchone()[0]
        
    @staticmethod    
    def get_all() -> List[CategoriaMusico]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_CATEGORIA_MUSICO)
            rows = cursor.fetchall()
            if rows:
                return [CategoriaMusicoRepo._monta_categoria_musico(row) for row in rows]
            return []
        
    @staticmethod
    def update(cm: CategoriaMusico) -> bool:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_UPDATE_CATEGORIA_MUSICO, (cm.id_categoria, cm.id_musico, cm.id))
                return cursor.rowcount > 0
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao atualizar cm: {e}")
            return False
    
    @staticmethod
    def delete(id: int) -> bool:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_DELETE_CATEGORIA_MUSICO, (id,))
            return cursor.rowcount > 0

    @classmethod
    def _monta_categoria_musico(cls, row) -> CategoriaMusico:
        cidade = Cidade(
            id=row['cidade_id'],
            nome=row['nome_cidade'],
            id_uf=Uf(id=row['uf_id'], nome=row['nome_uf'])
        )
        usuario = Usuario(
                id=row['id_musico'],
                nome=nome if (nome := row['nome_musico']) else None,
                sobrenome=sobrenome if (sobrenome := row['sobrenome_musico']) else None,
                nome_usuario=nome_usuario if (nome_usuario := row['nome_usuario_musico']) else None,
                senha=None,
                email=email if (email := row['email_musico']) else None,
                cpf=None,
                telefone=None,
                genero=None,
                logradouro=None,
                numero=None,
                bairro=None,
                complemento=None,
                cep=None,
                id_cidade=None,
                data_nascimento=None,
                verificado=None,
                tipo_usuario=None
        )
        musico = Musico(id=usuario, experiencia=row['experiencia'])
        categoria = Categoria(
            id=row['id_categoria'],
            nome=row['nome_categoria'],
            descricao=row['descricao_categoria']
        )
        return CategoriaMusico(id=row["id"], id_categoria=categoria, id_musico=musico)
