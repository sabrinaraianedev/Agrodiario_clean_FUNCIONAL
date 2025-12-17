from src.dominio.repositorios.TalhaoRepositorio import TalhaoRepositorio
from src.aplicacao.dto.talhao.ListTalhaoDTO import ListTalhaoOutputDTO

class ListTalhaoUseCase:
    def __init__(self, repo: TalhaoRepositorio):
        self.repo = repo

    def execute(self) -> ListTalhaoOutputDTO:
        talhoes = self.repo.listar()

        return ListTalhaoOutputDTO(
            talhoes=[
                {
                    "id": t.id,
                    "nome": t.nome,
                    "area": t.area,
                    "fazenda_id": t.fazenda_id
                }
                for t in talhoes
            ]
        )
