from dataclasses import dataclass

@dataclass
class Contratacao:
    id: int
    id_agendamento: int
    data_hora: str
    valor: float
    status_pagamento: str
    nota: float
    comentario: str
    autor: str