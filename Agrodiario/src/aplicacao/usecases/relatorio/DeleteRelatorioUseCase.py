from src.dominio.repositorios.RelatorioRepositorio import RelatorioRepositorio
from src.aplicacao.dto.relatorio.DeleteRelatorioDTO import (
    DeleteRelatorioInputDTO,
    DeleteRelatorioOutputDTO,
)

class DeleteRelatorioUseCase:
    def __init__(self, repo: RelatorioRepositorio):
        self.repo = repo

    def execute(self, input_dto: DeleteRelatorioInputDTO) -> DeleteRelatorioOutputDTO:
        sucesso = self.repo.remover(input_dto.id)

        if sucesso:
            return DeleteRelatorioOutputDTO(True, "Relatório removido")

        return DeleteRelatorioOutputDTO(False, "Relatório não encontrado")
