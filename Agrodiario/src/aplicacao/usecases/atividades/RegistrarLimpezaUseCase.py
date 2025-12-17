from src.dominio.entities.Limpeza import Limpeza
from src.dominio.repositorios.AtividadeRepositorio import AtividadeRepositorio
from src.aplicacao.dto.atividades.RegistrarLimpezaDTO import (
    RegistrarLimpezaInputDTO,
    RegistrarLimpezaOutputDTO,
)

class RegistrarLimpezaUseCase:
    def __init__(self, repo: AtividadeRepositorio):
        self.repo = repo

    def execute(self, input_dto: RegistrarLimpezaInputDTO) -> RegistrarLimpezaOutputDTO:
        limpeza = Limpeza.registrar(
            input_dto.data,
            input_dto.talhao_id
        )

        self.repo.salvar(limpeza)

        return RegistrarLimpezaOutputDTO(True, "Limpeza registrada")
