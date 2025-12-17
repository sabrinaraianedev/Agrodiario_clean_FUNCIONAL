class Talhao:
    __permitir_init = False

    def __init__(self, nome, area, fazenda_id):
        if not Talhao.__permitir_init:
            raise Exception("Use Talhao.criar()")

        self.nome = nome
        self.area = area
        self.fazenda_id = fazenda_id

    @classmethod
    def criar(cls, nome, area, fazenda_id):
        if area <= 0:
            raise ValueError("Área inválida")

        cls.__permitir_init = True
        talhao = cls(nome, area, fazenda_id)
        cls.__permitir_init = False
        return talhao
