from dataclasses import dataclass

@dataclass
class Agendamento:
    id: int
    id_musico: int
    id_contratante: int
    id_agenda: int
    id_servico: int
    descricao: str
    valor: float
    data_hora: str
    taxa_aprovacao: float
    aprovado: bool