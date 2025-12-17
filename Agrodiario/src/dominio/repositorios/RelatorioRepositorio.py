from src.dominio.entities.RelatorioTalhao import RelatorioTalhao

class RelatorioRepositorio:
    def buscar_por_id(self, id: str) -> RelatorioTalhao | None:
        raise NotImplementedError

    def listar(self) -> list[RelatorioTalhao]:
        raise NotImplementedError

    def listar_por_talhao(self, talhao_id: str) -> list[RelatorioTalhao]:
        raise NotImplementedError

    def salvar(self, relatorio: RelatorioTalhao) -> None:
        raise NotImplementedError

    def atualizar(self, relatorio: RelatorioTalhao) -> None:
        raise NotImplementedError

    def remover(self, id: str) -> bool:
        raise NotImplementedError
