from dataclasses import dataclass

@dataclass
class Agenda:
    id: int
    id_musico: int
    data_hora: str
    disponivel: bool
