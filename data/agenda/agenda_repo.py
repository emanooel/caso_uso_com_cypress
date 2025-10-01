import sqlite3
from typing import List, Optional
from data.agenda.agenda_model import Agenda
from data.agenda.agenda_sql import *
from data.musico.musico_model import Musico
from data.usuario.usuario_model import Usuario
from data.util.util import get_connection

class AgendaRepo:
    @staticmethod
    def create_table():
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_CREATE_TABLE_AGENDA)
                return True
        except Exception as e:
            print(f"Erro ao criar tabela: {e}")
            return False
        
    @staticmethod
    def insert(agenda: Agenda) -> Optional[int]:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_INSERT_AGENDA, (agenda.id_musico, agenda.data_hora, agenda.disponivel))
                return cursor.lastrowid
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao inserir agenda: {e}")
            return None
        
    @staticmethod        
    def get_by_id(id: int) -> Optional[Agenda]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_AGENDA_BY_ID, (id,))
            row = cursor.fetchone() 
            if row:
                return AgendaRepo._monta_agenda(row)
            return None
        
    @staticmethod        
    def get_by_id_musico(id_musico: int) -> Optional[Agenda]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_AGENDA_BY_ID_MUSICO, (id_musico,))
            rows = cursor.fetchall() 
            if rows:
                return [AgendaRepo._monta_agenda(row) for row in rows]
            return None
        
    @staticmethod    
    def get_all_paged( page_number: int=1, page_size: int=10) -> List[Agenda]:
        limit = page_size
        offset = (page_number - 1) * page_size
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_RANGE_AGENDA, (limit, offset))
            rows = cursor.fetchall()
            if rows:
                return [AgendaRepo._monta_agenda(row) for row in rows]
            return []
        
    @staticmethod    
    def search_paged( termo: str, page_number: int=1, page_size: int=10) -> List[Agenda]:
        limit = page_size
        offset = (page_number - 1) * page_size
        termo = f"%{termo}%"
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_RANGE_BUSCA_AGENDA, (termo, limit, offset))
            rows = cursor.fetchall()
            if rows:
                return [AgendaRepo._monta_agenda(row) for row in rows]
            return []
        
    @staticmethod    
    def count() -> int:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_COUNT_AGENDA)
            return cursor.fetchone()[0]
        
    @staticmethod    
    def get_all() -> List[Agenda]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_AGENDA)
            rows = cursor.fetchall()
            if rows:
                return [AgendaRepo._monta_agenda(row) for row in rows]
            return []
    
    @staticmethod
    def update( agenda: Agenda) -> bool:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_UPDATE_AGENDA, (agenda.id_musico, agenda.data_hora, agenda.disponivel, agenda.id))
                return cursor.rowcount > 0
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao atualizar agenda: {e}")
            return None
    
    @staticmethod
    def delete(id: int) -> bool:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_DELETE_AGENDA, (id,))
            return cursor.rowcount > 0

    @classmethod
    def _monta_agenda(cls, row) -> Agenda:
        usuario = Usuario(
            id=row["usuario_id"],
            id_cidade=row["id_cidade"],
            nome=row["nome"],
            sobrenome=row["sobrenome"],
            nome_usuario=row["nome_usuario"],
            senha=None,
            email=row["email"],
            cpf=None,
            telefone=row["telefone"],
            genero=row["genero"],
            logradouro=None,
            numero=None,
            bairro=None,
            complemento=None,
            cep=None,
            data_nascimento=row["data_nascimento"],
            verificado=row["verificado"],
            tipo_usuario=None,
            foto_perfil=row["foto_perfil"],
            foto_banner=row["foto_banner"],
            descricao=row["descricao"],
            data_cadastro=row["data_cadastro"]
        )
        musico = Musico(id=usuario, experiencia=row['experiencia'])
        return Agenda(id=row["id"], id_musico=musico, data_hora=row['data_hora'], disponivel=row['disponivel'])

