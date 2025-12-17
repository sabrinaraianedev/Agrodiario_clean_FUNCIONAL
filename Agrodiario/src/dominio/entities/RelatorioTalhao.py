class RelatorioTalhao:
    __permitir_init = False

    def __init__(self, talhao_id, atividades):
        if not RelatorioTalhao.__permitir_init:
            raise Exception("Use RelatorioTalhao.gerar()")

        self.talhao_id = talhao_id
        self.atividades = atividades

    @classmethod
    def gerar(cls, talhao_id, atividades):
        if not atividades:
            raise ValueError("Relatório sem atividades")

        cls.__permitir_init = True
        relatorio = cls(talhao_id, atividades)
        cls.__permitir_init = False
        return relatorio
