class RegistrarPreparacaoSoloInputDTO:
    def __init__(self, data, talhao_id: str, metodo: str):
        self.data = data
        self.talhao_id = talhao_id
        self.metodo = metodo


class RegistrarPreparacaoSoloOutputDTO:
    def __init__(self, id: str, metodo: str):
        self.id = id
        self.metodo = metodo
