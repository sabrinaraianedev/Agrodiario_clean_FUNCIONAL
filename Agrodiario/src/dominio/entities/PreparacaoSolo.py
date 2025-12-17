from src.dominio.entities.AtividadeAgricola import AtividadeAgricola

class PreparacaoSolo(AtividadeAgricola):
    __permitir_init = False

    def __init__(self, data, talhao_id, metodo):
        if not PreparacaoSolo.__permitir_init:
            raise Exception("Use PreparacaoSolo.registrar()")

        super().__init__(data, talhao_id)
        self.metodo = metodo

    @classmethod
    def registrar(cls, data, talhao_id, metodo):
        if not metodo:
            raise ValueError("Método obrigatório")

        cls.__permitir_init = True
        prep = cls(data, talhao_id, metodo)
        cls.__permitir_init = False
        return prep
