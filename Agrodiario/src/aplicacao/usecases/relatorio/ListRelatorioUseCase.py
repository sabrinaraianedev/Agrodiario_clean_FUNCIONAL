from src.dominio.repositorios.RelatorioRepositorio import RelatorioRepositorio
from src.aplicacao.dto.relatorio.ListRelatorioDTO import ListRelatorioOutputDTO

class ListRelatorioUseCase:
    def __init__(self, repo: RelatorioRepositorio):
        self.repo = repo

    def execute(self) -> ListRelatorioOutputDTO:
        relatorios = self.repo.listar()

        return ListRelatorioOutputDTO(
            relatorios=[
                {
                    "id": r.id,
                    "talhao_id": r.talhao_id,
                    "data": r.data
                }
                for r in relatorios
            ]
        )
