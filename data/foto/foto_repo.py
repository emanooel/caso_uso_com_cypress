import sqlite3
from typing import List, Optional
from data.foto.foto_model import Foto
from data.galeria.galeria_model import Galeria
from data.foto.foto_sql import *
from data.musico.musico_model import Musico
from data.usuario.usuario_model import Usuario
from data.util.util import get_connection


class FotoRepo:
    @staticmethod
    def create_table():
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_CREATE_TABLE_FOTO)
                return True
        except Exception as e:
            print(f"Erro ao criar tabela: {e}")
            return False

    @staticmethod
    def insert(foto: Foto) -> Optional[int]:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    SQL_INSERT_FOTO, (foto.id_galeria, foto.url, foto.descricao)
                )
                return cursor.lastrowid
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao inserir foto: {e}")
            return None

    @staticmethod
    def get_by_id(id: int) -> Optional[Foto]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_FOTO_BY_ID, (id,))
            row = cursor.fetchone()
            if row:
                return FotoRepo._montar_foto(row)
            return None
        
    @staticmethod
    def get_aprovadas_by_id_galeria(id_galeria: int) -> Optional[Foto]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_FOTOS_APROVADAS_BY_GALERIA, (id_galeria,))
            rows = cursor.fetchall()
            if rows:
                return [FotoRepo._montar_foto(row) for row in rows]
            return None
        
    @staticmethod
    def get_desaprovadas() -> Optional[Foto]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_FOTOS_DESAPROVADAS)
            rows = cursor.fetchall()
            if rows:
                return [FotoRepo._montar_foto(row) for row in rows]
            return None
        
    @staticmethod
    def get_desaprovadas_by_id_galeria(id_musico: int) -> Optional[Foto]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_FOTOS_DESAPROVADAS_BY_GALERIA, (id_musico, ))
            rows = cursor.fetchall()
            if rows:
                return [FotoRepo._montar_foto(row) for row in rows]
            return []
        
    @staticmethod
    def count() -> int:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_COUNT_FOTO)
            return cursor.fetchone()[0]
        
    @staticmethod
    def count_by_galeria(id_galeria: int) -> int:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_COUNT_FOTO_BY_GALERIA, (id_galeria, ))
            return cursor.fetchone()[0]

    @staticmethod
    def get_all() -> List[Foto]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_FOTO)
            rows = cursor.fetchall()
            if rows:
                return [FotoRepo._montar_foto(row) for row in rows]
            return []

    @staticmethod
    def update(foto: Foto) -> bool:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                SQL_UPDATE_FOTO, (foto.id_galeria, foto.url, foto.descricao, foto.id)
            )
            return cursor.rowcount > 0
        
    @staticmethod
    def update_aprovacao(foto: Foto) -> bool:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_UPDATE_IS_FOTO_APROVADA, (foto.is_foto_aprovada, foto.id))
            return cursor.rowcount > 0
    
    @staticmethod
    def delete(id: int) -> bool:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_DELETE_FOTO, (id,))
            return cursor.rowcount > 0

    @classmethod
    def _montar_foto(cls, row):
        foto = Foto(
            id=row["id"],
            id_galeria=Galeria(
                id=row["id_galeria"],
                id_musico=Musico(
                    id=Usuario(
                        id=row['id_musico'],
                        nome=row['nome_musico'],
                        sobrenome=row['sobrenome_musico'],
                        nome_usuario=row['nome_usuario_musico'],
                        senha=None,
                        email=row['email_musico'],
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
                        tipo_usuario=None),
                    experiencia=row['experiencia']),
                nome=row["nome_galeria"],
                descricao=row["descricao_galeria"],
                data_criacao=row['data_criacao_galeria']
            ),
            url=row["url"],
            descricao=row["descricao"],
            is_foto_aprovada=bool(row["is_foto_aprovada"]),
            data_upload=row['data_upload']
        )
        return foto
