from src.dominio.entities.AtividadeAgricola import AtividadeAgricola
from src.dominio.enums.TipoAdubacao import TipoAdubacao

class Adubacao(AtividadeAgricola):
    __permitir_init = False

    def __init__(self, data, talhao_id, tipo, adubo):
        if not Adubacao.__permitir_init:
            raise Exception("Use Adubacao.registrar()")

        super().__init__(data, talhao_id)
        self.tipo = tipo
        self.adubo = adubo

    @classmethod
    def registrar(cls, data, talhao_id, tipo, adubo):
        if not isinstance(tipo, TipoAdubacao):
            raise ValueError("Tipo de adubação inválido")

        cls.__permitir_init = True
        adubacao = cls(data, talhao_id, tipo, adubo)
        cls.__permitir_init = False
        return adubacao

