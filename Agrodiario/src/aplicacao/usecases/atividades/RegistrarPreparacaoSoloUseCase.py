from src.dominio.entities.PreparacaoSolo import PreparacaoSolo
from src.dominio.repositorios.AtividadeRepositorio import AtividadeRepositorio
from src.aplicacao.dto.atividades.RegistrarPreparacaoSoloDTO import (
    RegistrarPreparacaoSoloInputDTO,
    RegistrarPreparacaoSoloOutputDTO,
)

class RegistrarPreparacaoSoloUseCase:
    def __init__(self, repo: AtividadeRepositorio):
        self.repo = repo

    def execute(
        self, input_dto: RegistrarPreparacaoSoloInputDTO
    ) -> RegistrarPreparacaoSoloOutputDTO:

        preparo = PreparacaoSolo.registrar(
            input_dto.data,
            input_dto.talhao_id,
            input_dto.metodo
        )

        self.repo.salvar(preparo)

        return RegistrarPreparacaoSoloOutputDTO(True, "Preparação do solo registrada")
