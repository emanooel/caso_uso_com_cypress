from dataclasses import dataclass

@dataclass
class Contratante:
    id: int
    nota: float | None
    numero_contratacoes: int | None
