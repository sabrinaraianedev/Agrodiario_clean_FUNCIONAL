class CreateTalhaoInputDTO:
    def __init__(self, nome: str, area: float, fazenda_id: str):
        self.nome = nome
        self.area = area
        self.fazenda_id = fazenda_id


class CreateTalhaoOutputDTO:
    def __init__(self, id: str, nome: str):
        self.id = id
        self.nome = nome
