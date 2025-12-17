class RegistrarLimpezaInputDTO:
    def __init__(self, data, talhao_id: str):
        self.data = data
        self.talhao_id = talhao_id


class RegistrarLimpezaOutputDTO:
    def __init__(self, id: str):
        self.id = id
