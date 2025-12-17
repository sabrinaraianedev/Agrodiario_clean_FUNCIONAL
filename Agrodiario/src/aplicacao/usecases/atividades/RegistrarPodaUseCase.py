from src.dominio.entities.Poda import Poda
from src.dominio.repositorios.AtividadeRepositorio import AtividadeRepositorio
from src.aplicacao.dto.atividades.RegistrarPodaDTO import (
    RegistrarPodaInputDTO,
    RegistrarPodaOutputDTO,
)

class RegistrarPodaUseCase:
    def __init__(self, repo: AtividadeRepositorio):
        self.repo = repo

    def execute(self, input_dto: RegistrarPodaInputDTO) -> RegistrarPodaOutputDTO:
        poda = Poda.registrar(
            input_dto.data,
            input_dto.talhao_id,
            input_dto.tipo
        )

        self.repo.salvar(poda)

        return RegistrarPodaOutputDTO(True, "Poda registrada")
