class UpdateFazendaInputDTO:
    def __init__(self, id: str, nome: str, localizacao: str, area_total: float):
        self.id = id
        self.nome = nome
        self.localizacao = localizacao
        self.area_total = area_total


class UpdateFazendaOutputDTO:
    def __init__(self, success: bool, message: str):
        self.success = success
        self.message = message
