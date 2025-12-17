from src.dominio.entities.AtividadeAgricola import AtividadeAgricola
from src.dominio.enums.TipoPoda import TipoPoda

class Poda(AtividadeAgricola):
    __permitir_init = False

    def __init__(self, data, talhao_id, tipo):
        if not Poda.__permitir_init:
            raise Exception("Use Poda.registrar()")

        super().__init__(data, talhao_id)
        self.tipo = tipo

    @classmethod
    def registrar(cls, data, talhao_id, tipo):
        if not isinstance(tipo, TipoPoda):
            raise ValueError("Tipo de poda inválido")

        cls.__permitir_init = True
        poda = cls(data, talhao_id, tipo)
        cls.__permitir_init = False
        return poda

