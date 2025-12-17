from datetime import date

class AtividadeAgricola:
    __permitir_init = False

    def __init__(self, data, talhao_id):
        if not AtividadeAgricola.__permitir_init:
            raise Exception("Use método de criação")

        if data > date.today():
            raise ValueError("Data futura inválida")

        self.data = data
        self.talhao_id = talhao_id

    @classmethod
    def _criar_base(cls, data, talhao_id):
        cls.__permitir_init = True
        atividade = cls(data, talhao_id)
        cls.__permitir_init = False
        return atividade
