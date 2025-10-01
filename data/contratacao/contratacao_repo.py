import sqlite3
from typing import List, Optional
from data.agenda.agenda_model import Agenda
from data.agendamento.agendamento_model import Agendamento
from data.contratacao.contratacao_sql import *
from data.contratante.contratante_model import Contratante
from data.musico.musico_model import Musico
from data.usuario.usuario_model import Usuario
from data.contratacao.contratacao_model import Contratacao
from data.util.util import get_connection

class ContratacaoRepo:
    @staticmethod
    def create_table():
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_CREATE_TABLE_CONTRATACAO)
                return True
        except Exception as e:
            print(f"Erro ao criar tabela: {e}")
            return False
    
    @staticmethod
    def insert( contratacao: Contratacao) -> Optional[int]:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_INSERT_CONTRATACAO, (
                    contratacao.id_agendamento,
                    contratacao.data_hora,
                    contratacao.valor,
                    contratacao.status_pagamento,
                    contratacao.nota,
                    contratacao.comentario,
                    contratacao.autor
                ))
                return cursor.lastrowid
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao inserir contratacao: {e}")
            return None

    @staticmethod
    def get_by_id( id: int) -> Optional[Contratacao]:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_CONTRATACAO_BY_ID, (id,))
            row = cursor.fetchone()
            if row:
                return ContratacaoRepo._monta_contratacao(row)
            return None

    @staticmethod
    def get_all_paged( page_number: int=1, page_size: int=10) -> List[Contratacao]:
        limit = page_size
        offset = (page_number - 1) * page_size
        with get_connection() as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_RANGE_CONTRATACAO, (limit, offset))
            rows = cursor.fetchall()
            if rows:
                return [ContratacaoRepo._monta_contratacao(row) for row in rows]
            return []

    @staticmethod
    def search_paged( termo: str, page_number: int=1, page_size: int=10) -> List[Contratacao]:
        limit = page_size
        offset = (page_number - 1) * page_size
        termo = f"%{termo}%"
        with get_connection() as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_RANGE_BUSCA_CONTRATACAO, (termo, termo, termo, termo, limit, offset))
            rows = cursor.fetchall()
            if rows:
                return [ContratacaoRepo._monta_contratacao(row) for row in rows]
            return []

    @staticmethod
    def count() -> int:
        with get_connection() as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_COUNT_CONTRATACAO)
            return cursor.fetchone()[0]

    @staticmethod
    def get_all() -> List[Contratacao]:
        with get_connection() as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute(SQL_SELECT_CONTRATACAO)
            rows = cursor.fetchall()
            if rows:
                return [ContratacaoRepo._monta_contratacao(row) for row in rows]
            return []

    @staticmethod
    def update( contratacao: Contratacao) -> bool:
        try:
            with get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(SQL_UPDATE_CONTRATACAO, (
                    contratacao.id_agendamento.id,
                    contratacao.data_hora,
                    contratacao.valor,
                    contratacao.status_pagamento,
                    contratacao.nota,
                    contratacao.comentario,
                    contratacao.autor,
                    contratacao.id
                ))
                return cursor.rowcount > 0
        except sqlite3.IntegrityError as e:
            print(f"Erro de integridade ao atualizar contratacao: {e}")
            return False

    @staticmethod
    def delete(id: int) -> bool:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(SQL_DELETE_CONTRATACAO, (id,))
            return cursor.rowcount > 0

    @classmethod
    def _monta_contratacao(cls, row) -> Contratacao:
        agendamento = Agendamento(
            id=row['agendamento_id'],
            id_musico=Musico(
                id=Usuario(
                    id=row['id_musico'],
                    nome=row['nome_musico'],
                    sobrenome=row['sobrenome_musico'],
                    nome_usuario=row['nome_usuario_musico'],
                    senha=None,
                    email=row['email_musico'],
                    id_cidade=row['id_cidade_musico'],
                    cpf=row['cpf_musico'],
                    telefone=row['telefone_musico'],
                    genero=None,
                    logradouro=None,
                    numero=None,
                    bairro=None,
                    complemento=None,
                    cep=None,
                    data_nascimento=None,
                    tipo_usuario=None,
                    foto_perfil=None,
                    foto_banner=None,
                    descricao=None,
                    verificado=False,
                    token_redefinicao=None,
                    token_expiracao=None,
                    data_cadastro=None
                ),
                experiencia=None
            ),
            id_contratante=Contratante(
                id=Usuario(
                    id=row['id_contratante'],
                    nome=row['nome_contratante'],
                    sobrenome=row['sobrenome_contratante'],
                    nome_usuario=row['nome_usuario_contratante'],
                    senha=None,
                    email=row['email_contratante'],
                    id_cidade=row['id_cidade_contratante'],
                    cpf=row['cpf_contratante'],
                    telefone=row['telefone_contratante'],
                    genero=None,
                    logradouro=None,
                    numero=None,
                    bairro=None,
                    complemento=None,
                    cep=None,
                    data_nascimento=None,
                    tipo_usuario=None,
                    foto_perfil=None,
                    foto_banner=None,
                    descricao=None,
                    verificado=False,
                    token_redefinicao=None,
                    token_expiracao=None,
                    data_cadastro=None
                ),
                nota=row['contratante_nota'],
                numero_contratacoes=row['contratante_numero_contratacoes']
            ),
            id_agenda=Agenda(
                id=row['id_agenda'],
                id_musico=row['id_musico'],
                data_hora=row['agenda_data_hora'] if 'agenda_data_hora' in row else None,
                disponivel=row['agenda_disponivel'] if 'agenda_disponivel' in row else None
            ),
            id_servico=row['id_servico'] if 'id_servico' in row else None,
            descricao=row['descricao'],
            valor=row['agendamento_valor'],
            data_hora=row['agendamento_data_hora'],
            taxa_aprovacao=row['taxa_aprovacao'],
            aprovado=row['aprovado']
        )

        return Contratacao(
            id=row['id'],
            id_agendamento=agendamento,
            data_hora=row['data_hora'],
            valor=row['valor'],
            status_pagamento=row['status_pagamento'],
            nota=row['nota'],
            comentario=row['comentario'],
            autor=row['autor']
        )


