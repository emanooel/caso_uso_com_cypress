from dataclasses import dataclass

@dataclass
class Foto:
    id: int
    id_galeria: int
    url: str
    descricao: str
    is_foto_aprovada: bool 
    data_upload: str
