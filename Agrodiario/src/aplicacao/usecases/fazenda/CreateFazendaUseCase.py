from src.dominio.entities.Fazenda import Fazenda
from src.dominio.repositorios.FazendaRepositorio import FazendaRepositorio
from src.aplicacao.dto.fazenda.CreateFazendaDTO import (
    CreateFazendaInputDTO,
    CreateFazendaOutputDTO,
)

class CreateFazendaUseCase:
    def __init__(self, repo: FazendaRepositorio):
        self.repo = repo

    def execute(self, input_dto: CreateFazendaInputDTO) -> CreateFazendaOutputDTO:
        fazenda = Fazenda.criar(
            input_dto.nome,
            input_dto.localizacao,
            input_dto.area_total
        )

        self.repo.salvar(fazenda)

        return CreateFazendaOutputDTO(fazenda.id, fazenda.nome)
