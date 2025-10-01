import sqlite3
from typing import List, Optional
from data.agenda.agenda_model import Agenda
from data.agendamento.agendamento_sql import *
from data.contratante.contratante_model import Contratante
from data.musico.musico_model import Musico
from data.servico.servico_model import Servico
from data.servico.servico_repo import ServicoRepo as servico_repo
from data.usuario.usuario_model import Usuario
from data.agendamento.agendamento_model import Agendamento
from data.util.util import get_connection

class AgendamentoRepo:
    @staticmethod
    def create_table():
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_CREATE_TABLE_AGENDAMENTO)
                return True
        except Exception as e:
            print(f"Erro ao criar tabela: {e}")
            return False

    @staticmethod
    def insert(agendamento: Agendamento) -> Optional[int]:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_INSERT_AGENDAMENTO, (
                    agendamento.id_musico,
                    agendamento.id_contratante,
                    agendamento.id_agenda,
                    agendamento.id_servico,
                    agendamento.descricao,
                    agendamento.valor,
                    agendamento.data_hora,
                    agendamento.taxa_aprovacao,
                    agendamento.aprovado
                ))
                return cursor.lastrowid
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao inserir agendamento: {e}")
            return None

    @staticmethod
    def get_by_id(id: int) -> Optional[Agendamento]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_AGENDAMENTO_BY_ID, (id,))
            row = cursor.fetchone()
            if row:
                return AgendamentoRepo._monta_agendamento(row)
            return None
        
    @staticmethod
    def get_by_tipo_servico(tipo_servico: str) -> Optional[Agendamento]:
        agendamentos_servico = servico_repo.search_paged(tipo_servico)
        if agendamentos_servico:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_SELECT_AGENDAMENTO_BY_TIPO, (agendamentos_servico[0].id, ))
                rows = cursor.fetchall()
                if rows:
                    return [AgendamentoRepo._monta_agendamento(row) for row in rows]
                return []
        return None
    
    @staticmethod
    def get_by_id_musico(id_musico: int) -> Optional[Agendamento]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_AGENDAMENTO_BY_MUSICO, (id_musico, ))
            rows = cursor.fetchall()
            if rows:
                return [(AgendamentoRepo._monta_agendamento(row)) for row in rows]
            return []
        
    @staticmethod
    def get_by_id_contratante(id_contratante: int) -> Optional[Agendamento]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_AGENDAMENTO_BY_CONTRATANTE, (id_contratante, ))
            rows = cursor.fetchall()
            if rows:
                return [(AgendamentoRepo._monta_agendamento(row)) for row in rows]
            return []
        
    @staticmethod
    def get_all_paged( page_number: int=1, page_size: int=10) -> List[Agendamento]:
        limit = page_size
        offset = (page_number - 1) * page_size
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_RANGE_AGENDAMENTO, (limit, offset))
            rows = cursor.fetchall()
            if rows:
                return [AgendamentoRepo._monta_agendamento(row) for row in rows]
            return []

    @staticmethod
    def search_paged( termo: str, page_number: int=1, page_size: int=10) -> List[Agendamento]:
        limit = page_size
        offset = (page_number - 1) * page_size
        termo = f"%{termo}%"
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_RANGE_BUSCA_AGENDAMENTO, (termo, termo, termo, termo, termo, limit, offset))
            rows = cursor.fetchall()
            if rows:
                return [AgendamentoRepo._monta_agendamento(row) for row in rows]
            return []

    @staticmethod
    def count() -> int:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_COUNT_AGENDAMENTO)
            return cursor.fetchone()[0]

    @staticmethod
    def get_all() -> List[Agendamento]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_AGENDAMENTO)
            rows = cursor.fetchall()
            if rows:
                return [AgendamentoRepo._monta_agendamento(row) for row in rows]
            return []

    @staticmethod
    def update(agendamento: Agendamento) -> bool:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_UPDATE_AGENDAMENTO, (
                    agendamento.id_musico.id.id,
                    agendamento.id_contratante.id.id,
                    agendamento.id_agenda.id,
                    agendamento.id_servico,
                    agendamento.descricao,
                    agendamento.valor,
                    agendamento.data_hora,
                    agendamento.taxa_aprovacao,
                    agendamento.aprovado,
                    agendamento.id
                ))
                return cursor.rowcount > 0
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao atualizar agendamento: {e}")
            return False

    @staticmethod
    def delete(id: int) -> bool:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_DELETE_AGENDAMENTO, (id,))
            return cursor.rowcount > 0

    @classmethod
    def _monta_agendamento(cls, row) -> Agendamento:
        musico = Musico(
            id=Usuario(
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
            ),
            experiencia=None
        )

        contratante = Contratante(
            id=Usuario(
                id=row['id_contratante'],
                nome=nome if (nome := row['nome_contratante']) else None,
                sobrenome=sobrenome if (sobrenome := row['sobrenome_contratante']) else None,
                nome_usuario=nome_usuario if (nome_usuario := row['nome_usuario_contratante']) else None,
                senha=None,
                email=email if (email := row['email_contratante']) else None,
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
            ),
            nota=None,
            numero_contratacoes=None
        )

        agenda = Agenda(
            id=row['id_agenda'],
            id_musico=row["id_musico"],
            data_hora=None,
            disponivel=None
        )

        servico = Servico(
            id=row['id_servico'],
            nome=nome_servico if(nome_servico := row['nome_servico']) else None
        )

        return Agendamento(
            id=row['id'],
            id_musico=musico,
            id_contratante=contratante,
            id_agenda=agenda,
            id_servico=servico,
            descricao=row['descricao'],
            valor=row['valor'],
            data_hora=row['data_hora'],
            taxa_aprovacao=row['taxa_aprovacao'],
            aprovado=bool(row['aprovado'])
        )
