class CreateFazendaInputDTO:
    def __init__(self, nome: str, localizacao: str, area_total: float):
        self.nome = nome
        self.localizacao = localizacao
        self.area_total = area_total


class CreateFazendaOutputDTO:
    def __init__(self, id: str, nome: str):
        self.id = id
        self.nome = nome
