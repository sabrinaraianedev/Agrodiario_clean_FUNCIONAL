from src.dominio.entities.RelatorioTalhao import RelatorioTalhao
from src.dominio.repositorios.AtividadeRepositorio import AtividadeRepositorio
from src.dominio.repositorios.RelatorioRepositorio import RelatorioRepositorio
from src.aplicacao.dto.relatorio.GerarRelatorioDTO import (
    GerarRelatorioInputDTO,
    GerarRelatorioOutputDTO,
)

class GerarRelatorioUseCase:
    def __init__(
        self,
        atividade_repo: AtividadeRepositorio,
        relatorio_repo: RelatorioRepositorio
    ):
        self.atividade_repo = atividade_repo
        self.relatorio_repo = relatorio_repo

    def execute(self, input_dto: GerarRelatorioInputDTO) -> GerarRelatorioOutputDTO:
        atividades = self.atividade_repo.listar_por_talhao(input_dto.talhao_id)

        relatorio = RelatorioTalhao.gerar(
            input_dto.talhao_id,
            atividades
        )

        self.relatorio_repo.salvar(relatorio)

        return GerarRelatorioOutputDTO(True, "Relatório gerado")
