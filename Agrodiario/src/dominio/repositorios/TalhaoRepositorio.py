from src.dominio.entities.Talhao import Talhao

class TalhaoRepositorio:
    def buscar_por_id(self, id: str) -> Talhao | None:
        raise NotImplementedError

    def listar(self) -> list[Talhao]:
        raise NotImplementedError

    def listar_por_fazenda(self, fazenda_id: str) -> list[Talhao]:
        raise NotImplementedError

    def salvar(self, talhao: Talhao) -> None:
        raise NotImplementedError

    def atualizar(self, talhao: Talhao) -> None:
        raise NotImplementedError

    def remover(self, id: str) -> bool:
        raise NotImplementedError
