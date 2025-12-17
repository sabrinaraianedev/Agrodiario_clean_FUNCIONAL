from typing import Optional, List
from src.dominio.entities.Fazenda import Fazenda


class FazendaRepositorio:
    def buscar_por_id(self, id: str) -> Optional[Fazenda]:
        raise NotImplementedError

    def listar(self) -> List[Fazenda]:
        raise NotImplementedError

    def salvar(self, fazenda: Fazenda) -> Fazenda:
        raise NotImplementedError

    def atualizar(self, fazenda: Fazenda) -> Fazenda:
        raise NotImplementedError

    def remover(self, id: str) -> bool:
        raise NotImplementedError
