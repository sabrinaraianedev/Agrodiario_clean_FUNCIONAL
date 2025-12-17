from src.dominio.entities.Talhao import Talhao
from src.dominio.repositorios.TalhaoRepositorio import TalhaoRepositorio
from src.aplicacao.dto.talhao.CreateTalhaoDTO import (
    CreateTalhaoInputDTO,
    CreateTalhaoOutputDTO,
)

class CreateTalhaoUseCase:
    def __init__(self, repo: TalhaoRepositorio):
        self.repo = repo

    def execute(self, input_dto: CreateTalhaoInputDTO) -> CreateTalhaoOutputDTO:
        talhao = Talhao.criar(
            input_dto.nome,
            input_dto.area,
            input_dto.fazenda_id
        )

        self.repo.salvar(talhao)

        return CreateTalhaoOutputDTO(
            id=talhao.id,
            message="Talhão criado com sucesso"
        )
