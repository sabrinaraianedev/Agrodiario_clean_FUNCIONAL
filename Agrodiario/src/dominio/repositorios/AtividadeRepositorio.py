from src.dominio.entities.AtividadeAgricola import AtividadeAgricola

class AtividadeRepositorio:
    def buscar_por_id(self, id: str) -> AtividadeAgricola | None:
        raise NotImplementedError

    def listar(self) -> list[AtividadeAgricola]:
        raise NotImplementedError

    def listar_por_talhao(self, talhao_id: str) -> list[AtividadeAgricola]:
        raise NotImplementedError

    def salvar(self, atividade: AtividadeAgricola) -> None:
        raise NotImplementedError

    def atualizar(self, atividade: AtividadeAgricola) -> None:
        raise NotImplementedError

    def remover(self, id: str) -> bool:
        raise NotImplementedError
