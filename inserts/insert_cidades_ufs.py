import ast
from data.util.util import get_connection
from data.uf.uf_repo import UfRepo as uf_repo
from data.cidade.cidade_repo import CidadeRepo as cidade_repo
from data.cidade.cidade_sql import SQL_INSERT_CIDADE
from data.uf.uf_sql import SQL_INSERT_UF
import sqlite3
import json



def open_json(file_path: str):
    try:
        with open(file_path, 'r', encoding='utf-8-sig') as file:
            return json.load(file)
    except Exception as e:
        raise Exception(f"Erro ao abrir o arquivo JSON: {e}")
    
def insert_ufs():
    ufs = [
    ('Acre', 'AC'),
    ('Alagoas', 'AL'),
    ('Amapá', 'AP'),
    ('Amazonas', 'AM'),
    ('Bahia', 'BA'),
    ('Ceará', 'CE'),
    ('Distrito Federal', 'DF'),
    ('Espírito Santo', 'ES'),
    ('Goiás', 'GO'),
    ('Maranhão', 'MA'),
    ('Mato Grosso', 'MT'),
    ('Mato Grosso do Sul', 'MS'),
    ('Minas Gerais', 'MG'),
    ('Pará', 'PA'),
    ('Paraíba', 'PB'),
    ('Paraná', 'PR'),
    ('Pernambuco', 'PE'),
    ('Piauí', 'PI'),
    ('Rio de Janeiro', 'RJ'),
    ('Rio Grande do Norte', 'RN'),
    ('Rio Grande do Sul', 'RS'),
    ('Rondônia', 'RO'),
    ('Roraima', 'RR'),
    ('Santa Catarina', 'SC'),
    ('São Paulo', 'SP'),
    ('Sergipe', 'SE'),
    ('Tocantins', 'TO')
    ]
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            if not uf_repo.get_all():
                cursor.executemany(SQL_INSERT_UF, ufs)
                print("Ufs inseridas com sucesso.")
            else:
                return False
    except sqlite3.IntegrityError as e:
        print("Erro de integridade:", e)
        return 0


def insert_cidades():
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            if not cidade_repo.get_all():
                json_cidades = open_json('inserts/cidades.json')
                json_estados = open_json('inserts/estados.json')
                values = list()
                for cidade in json_cidades:
                    nome_uf = next((e['nome'] for e in json_estados if e['codigo_uf'] == cidade["codigo_uf"]), None)
                    id_uf = get_id_uf(nome_uf)
                    values.append((cidade['nome'], id_uf))
                cursor.executemany(
                    SQL_INSERT_CIDADE,
                    values
                )
                print("Cidades inseridas com sucesso.")
            else: 
                return False
    except sqlite3.IntegrityError as e:
        print("Erro de integridade:", e)
        return 0


def get_id_uf(nome_uf: str) -> int:
    uf = uf_repo.get_by_name(nome_uf)
    return uf.id
    
    
def insert_cidade_uf():
    insert_ufs()
    insert_cidades()
