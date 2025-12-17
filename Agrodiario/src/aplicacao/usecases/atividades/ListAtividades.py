from src.dominio.repositorios.AtividadeRepositorio import AtividadeRepositorio
from src.aplicacao.dto.atividades.ListAtividadeDTO import ListAtividadeOutputDTO

class ListAtividadesUseCase:
    def __init__(self, repo: AtividadeRepositorio):
        self.repo = repo

    def execute(self) -> ListAtividadeOutputDTO:
        atividades = self.repo.listar()

        return ListAtividadeOutputDTO(
            atividades=[
                {
                    "id": a.id,
                    "data": a.data,
                    "talhao_id": a.talhao_id,
                    "tipo": a.__class__.__name__
                }
                for a in atividades
            ]
        )
