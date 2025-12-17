class Fazenda:
    __permitir_init = False

    def __init__(self, nome, localizacao, area_total, id=None):
        if not Fazenda.__permitir_init:
            raise Exception("Use Fazenda.criar()")

        self.id = id
        self.nome = nome
        self.localizacao = localizacao
        self.area_total = area_total
        self.talhoes = []

    @classmethod
    def criar(cls, nome, localizacao, area_total):
        if not nome:
            raise ValueError("Nome obrigatório")
        if area_total is None or area_total <= 0:
            raise ValueError("Área inválida")

        cls.__permitir_init = True
        fazenda = cls(nome, localizacao, area_total)
        cls.__permitir_init = False
        return fazenda

    def adicionar_talhao(self, talhao):
        area_usada = sum(t.area for t in self.talhoes)
        if area_usada + talhao.area > self.area_total:
            raise ValueError("Área do talhão excede a área da fazenda")
        self.talhoes.append(talhao)
