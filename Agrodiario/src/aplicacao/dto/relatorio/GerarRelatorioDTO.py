class GerarRelatorioInputDTO:
    def __init__(self, talhao_id: str, data_inicio=None, data_fim=None):
        self.talhao_id = talhao_id
        self.data_inicio = data_inicio
        self.data_fim = data_fim


class GerarRelatorioOutputDTO:
    def __init__(self, talhao_id: str, atividades: list):
        self.talhao_id = talhao_id
        self.atividades = atividades
