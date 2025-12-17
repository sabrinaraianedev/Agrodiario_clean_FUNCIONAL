from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.dominio.repositorios.FazendaRepositorio import FazendaRepositorio
from src.dominio.entities.Fazenda import Fazenda
from src.infra.bd.sqlalchemy.models import FazendaModel

engine = create_engine("sqlite:///agrodiario.db")
Session = sessionmaker(bind=engine)


class FazendaRepositorioSqlAlchemy(FazendaRepositorio):

    def salvar(self, fazenda: Fazenda):
        session = Session()
        model = FazendaModel(
            id=fazenda.id,
            nome=fazenda.nome,
            localizacao=fazenda.localizacao,
            area_total=fazenda.area_total
        )
        session.add(model)
        session.commit()
        session.close()

    def listar(self):
        session = Session()
        modelos = session.query(FazendaModel).all()
        session.close()
        return [
            Fazenda.reconstituir(
                m.id, m.nome, m.localizacao, m.area_total
            ) for m in modelos
        ]

    def buscar_por_id(self, id: str):
        session = Session()
        m = session.query(FazendaModel).filter_by(id=id).first()
        session.close()

        if not m:
            return None

        return Fazenda.reconstituir(
            m.id, m.nome, m.localizacao, m.area_total
        )

    def atualizar(self, fazenda: Fazenda):
        session = Session()
        session.query(FazendaModel).filter_by(id=fazenda.id).update({
            "nome": fazenda.nome,
            "localizacao": fazenda.localizacao,
            "area_total": fazenda.area_total
        })
        session.commit()
        session.close()

    def remover(self, id: str) -> bool:
        session = Session()
        linhas = session.query(FazendaModel).filter_by(id=id).delete()
        session.commit()
        session.close()
        return linhas > 0
