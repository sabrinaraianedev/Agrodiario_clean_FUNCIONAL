from src.dominio.repositorios.AtividadeRepositorio import AtividadeRepositorio
from src.aplicacao.dto.atividades.DeleteAtividadeDTO import (
    DeleteAtividadeInputDTO,
    DeleteAtividadeOutputDTO,
)

class DeleteAtividadeUseCase:
    def __init__(self, repo: AtividadeRepositorio):
        self.repo = repo

    def execute(self, input_dto: DeleteAtividadeInputDTO) -> DeleteAtividadeOutputDTO:
        sucesso = self.repo.remover(input_dto.id)

        if sucesso:
            return DeleteAtividadeOutputDTO(True, "Atividade removida")

        return DeleteAtividadeOutputDTO(False, "Atividade não encontrada")
