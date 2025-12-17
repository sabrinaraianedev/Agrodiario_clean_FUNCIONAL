class UpdateTalhaoInputDTO:
    def __init__(self, id: str, nome: str, area: float):
        self.id = id
        self.nome = nome
        self.area = area


class UpdateTalhaoOutputDTO:
    def __init__(self, success: bool, message: str):
        self.success = success
        self.message = message
