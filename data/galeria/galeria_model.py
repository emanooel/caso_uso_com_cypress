from dataclasses import dataclass
from typing import Optional

@dataclass
class Galeria:
    id: int
    id_musico: int
    nome: str
    descricao: str
    data_criacao: str 

