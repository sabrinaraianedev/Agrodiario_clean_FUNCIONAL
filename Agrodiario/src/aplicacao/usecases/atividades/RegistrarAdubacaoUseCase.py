from src.dominio.entities.Adubacao import Adubacao
from src.dominio.repositorios.AtividadeRepositorio import AtividadeRepositorio
from src.aplicacao.dto.atividades.RegistrarAdubacaoDTO import (
    RegistrarAdubacaoInputDTO,
    RegistrarAdubacaoOutputDTO,
)

class RegistrarAdubacaoUseCase:
    def __init__(self, repo: AtividadeRepositorio):
        self.repo = repo

    def execute(self, input_dto: RegistrarAdubacaoInputDTO) -> RegistrarAdubacaoOutputDTO:
        adubacao = Adubacao.registrar(
            input_dto.data,
            input_dto.talhao_id,
            input_dto.tipo,
            input_dto.adubo
        )

        self.repo.salvar(adubacao)

        return RegistrarAdubacaoOutputDTO(True, "Adubação registrada")

