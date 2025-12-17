from src.dominio.entities.AtividadeAgricola import AtividadeAgricola

class Limpeza(AtividadeAgricola):
    __permitir_init = False

    def __init__(self, data, talhao_id):
        if not Limpeza.__permitir_init:
            raise Exception("Use Limpeza.registrar()")

        super().__init__(data, talhao_id)

    @classmethod
    def registrar(cls, data, talhao_id):
        cls.__permitir_init = True
        limpeza = cls(data, talhao_id)
        cls.__permitir_init = False
        return limpeza
