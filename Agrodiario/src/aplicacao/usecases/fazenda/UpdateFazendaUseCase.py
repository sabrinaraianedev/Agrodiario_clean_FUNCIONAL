from src.dominio.repositorios.FazendaRepositorio import FazendaRepositorio
from src.aplicacao.dto.fazenda.UpdateFazendaDTO import (
    UpdateFazendaInputDTO,
    UpdateFazendaOutputDTO,
)

class UpdateFazendaUseCase:
    def __init__(self, repo: FazendaRepositorio):
        self.repo = repo

    def execute(self, input_dto: UpdateFazendaInputDTO) -> UpdateFazendaOutputDTO:
        fazenda = self.repo.buscar_por_id(input_dto.id)

        if not fazenda:
            return UpdateFazendaOutputDTO(False, "Fazenda não encontrada")

        fazenda.atualizar_dados(
            input_dto.nome,
            input_dto.localizacao,
            input_dto.area_total
        )

        self.repo.atualizar(fazenda)
        return UpdateFazendaOutputDTO(True, "Fazenda atualizada")
