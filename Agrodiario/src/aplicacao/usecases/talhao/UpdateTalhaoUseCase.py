from src.dominio.repositorios.TalhaoRepositorio import TalhaoRepositorio
from src.aplicacao.dto.talhao.UpdateTalhaoDTO import (
    UpdateTalhaoInputDTO,
    UpdateTalhaoOutputDTO,
)

class UpdateTalhaoUseCase:
    def __init__(self, repo: TalhaoRepositorio):
        self.repo = repo

    def execute(self, input_dto: UpdateTalhaoInputDTO) -> UpdateTalhaoOutputDTO:
        talhao = self.repo.buscar_por_id(input_dto.id)

        if not talhao:
            return UpdateTalhaoOutputDTO(False, "Talhão não encontrado")

        talhao.atualizar_dados(
            input_dto.nome,
            input_dto.area
        )

        self.repo.atualizar(talhao)

        return UpdateTalhaoOutputDTO(True, "Talhão atualizado")
