from src.dominio.enums.TipoPoda import TipoPoda

class RegistrarPodaInputDTO:
    def __init__(self, data, talhao_id: str, tipo: TipoPoda):
        self.data = data
        self.talhao_id = talhao_id
        self.tipo = tipo


class RegistrarPodaOutputDTO:
    def __init__(self, id: str, tipo: str):
        self.id = id
        self.tipo = tipo
