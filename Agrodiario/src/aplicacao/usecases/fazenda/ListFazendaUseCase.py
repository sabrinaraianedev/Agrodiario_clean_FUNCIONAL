from src.dominio.repositorios.FazendaRepositorio import FazendaRepositorio
from src.aplicacao.dto.fazenda.ListFazendaDTO import ListFazendaOutputDTO

class ListFazendaUseCase:
    def __init__(self, repo: FazendaRepositorio):
        self.repo = repo

    def execute(self) -> ListFazendaOutputDTO:
        fazendas = self.repo.listar()

        return ListFazendaOutputDTO(
            fazendas=[
                {
                    "id": f.id,
                    "nome": f.nome,
                    "localizacao": f.localizacao,
                    "area_total": f.area_total
                }
                for f in fazendas
            ]
        )
