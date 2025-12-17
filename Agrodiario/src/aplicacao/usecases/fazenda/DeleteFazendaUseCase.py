from src.dominio.repositorios.FazendaRepositorio import FazendaRepositorio
from src.aplicacao.dto.fazenda.DeleteFazendaDTO import (
    DeleteFazendaInputDTO,
    DeleteFazendaOutputDTO,
)

class DeleteFazendaUseCase:
    def __init__(self, repo: FazendaRepositorio):
        self.repo = repo

    def execute(self, input_dto: DeleteFazendaInputDTO) -> DeleteFazendaOutputDTO:
        sucesso = self.repo.remover(input_dto.id)

        if sucesso:
            return DeleteFazendaOutputDTO(True, "Fazenda removida")

        return DeleteFazendaOutputDTO(False, "Fazenda não encontrada")
