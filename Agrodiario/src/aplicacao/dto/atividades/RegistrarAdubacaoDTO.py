from src.dominio.enums.TipoAdubacao import TipoAdubacao

class RegistrarAdubacaoInputDTO:
    def __init__(self, data, talhao_id: str, tipo: TipoAdubacao, adubo: str):
        self.data = data
        self.talhao_id = talhao_id
        self.tipo = tipo
        self.adubo = adubo


class RegistrarAdubacaoOutputDTO:
    def __init__(self, id: str, adubo: str):
        self.id = id
        self.adubo = adubo
