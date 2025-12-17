from src.dominio.repositorios.TalhaoRepositorio import TalhaoRepositorio
from src.aplicacao.dto.talhao.DeleteTalhaoDTO import (
    DeleteTalhaoInputDTO,
    DeleteTalhaoOutputDTO,
)

class DeleteTalhaoUseCase:
    def __init__(self, repo: TalhaoRepositorio):
        self.repo = repo

    def execute(self, input_dto: DeleteTalhaoInputDTO) -> DeleteTalhaoOutputDTO:
        sucesso = self.repo.remover(input_dto.id)

        if sucesso:
            return DeleteTalhaoOutputDTO(True, "Talhão removido")

        return DeleteTalhaoOutputDTO(False, "Talhão não encontrado")
