import sqlite3
from typing import List, Optional
from data.oferta_servico.os_sql import *
from data.musico.musico_model import Musico
from data.usuario.usuario_model import Usuario
from data.cidade.cidade_model import Cidade
from data.uf.uf_model import Uf
from data.oferta_servico.os_model import OfertaServico
from data.servico.servico_model import Servico
from data.util.util import get_connection

class OfertaServicoRepo:
    @staticmethod
    def create_table():
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_CREATE_TABLE_OFERTA_SERVICO)
                return True
        except Exception as e:
            print(f"Erro ao criar tabela: {e}")
            return False
        
    @staticmethod    
    def insert(os: OfertaServico) -> Optional[int]:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_INSERT_OFERTA_SERVICO, (os.id_servico, os.id_musico))
                return cursor.lastrowid
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao inserir os: {e}")
            return None
        
    @staticmethod    
    def get_by_id(id: int) -> Optional[OfertaServico]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_OFERTA_SERVICO_BY_ID, (id,))
            row = cursor.fetchone() 
            if row:
                return OfertaServicoRepo._monta_oferta_servico(row)
            return None
        
    @staticmethod    
    def get_all_paged(page_number: int=1, page_size: int=10) -> List[OfertaServico]:
        limit = page_size
        offset = (page_number - 1) * page_size
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_RANGE_OFERTA_SERVICO, (limit, offset))
            rows = cursor.fetchall()
            if rows:
                return [OfertaServicoRepo._monta_oferta_servico(row) for row in rows]
            return []
        
    @staticmethod
    def search_paged(termo: str, page_number: int=1, page_size: int=10) -> List[OfertaServico]:
        limit = page_size
        offset = (page_number - 1) * page_size
        termo = f"%{termo}%"
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_RANGE_BUSCA_OFERTA_SERVICO, (termo, limit, offset))
            rows = cursor.fetchall()
            if rows:
                return [OfertaServicoRepo._monta_oferta_servico(row) for row in rows]
            return []
        
    @staticmethod    
    def count() -> int:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_COUNT_OFERTA_SERVICO)
            return cursor.fetchone()[0]
       
    @staticmethod    
    def get_all() -> List[OfertaServico]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_OFERTA_SERVICO)
            rows = cursor.fetchall()
            if rows:
                return [OfertaServicoRepo._monta_oferta_servico(row) for row in rows]
            return []
    
    @staticmethod
    def update(os: OfertaServico) -> bool:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_UPDATE_OFERTA_SERVICO, (os.id_servico, os.id_musico, os.id))
                return cursor.rowcount > 0
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao atualizar os: {e}")
            return None
    
    @staticmethod
    def delete(id: int) -> bool:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_DELETE_OFERTA_SERVICO, (id,))
            return cursor.rowcount > 0

    @classmethod
    def _monta_oferta_servico(cls, row) -> OfertaServico:
        cidade = Cidade(
            id=row['cidade_id'],
            nome=row['nome_cidade'],
            id_uf=Uf(id=row['uf_id'], nome=row['nome_uf'])
        )
        usuario = Usuario(
                id=row["id"],
                id_cidade=cidade,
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
                verificado=row["verificado"],
                tipo_usuario=row["tipo_usuario"],
                foto_perfil=row["foto_perfil"],
                foto_banner=row["foto_banner"],
                descricao=row["descricao"],
                data_cadastro=row["data_cadastro"]
        )
        musico = Musico(id=usuario, experiencia=row['experiencia'])
        servico = Servico(
            id=row['id_servico'],
            nome=row['nome_servico']
        )
        return OfertaServico(id=row["id"], id_servico=servico, id_musico=musico)

