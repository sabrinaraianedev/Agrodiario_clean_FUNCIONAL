from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.dominio.repositorios.TalhaoRepositorio import TalhaoRepositorio
from src.dominio.entities.Talhao import Talhao
from src.infra.bd.sqlalchemy.models import TalhaoModel

engine = create_engine("sqlite:///agrodiario.db")
Session = sessionmaker(bind=engine)


class TalhaoRepositorioSqlAlchemy(TalhaoRepositorio):

    def salvar(self, talhao: Talhao):
        session = Session()
        model = TalhaoModel(
            id=talhao.id,
            nome=talhao.nome,
            area=talhao.area,
            fazenda_id=talhao.fazenda_id
        )
        session.add(model)
        session.commit()
        session.close()

    def listar(self):
        session = Session()
        modelos = session.query(TalhaoModel).all()
        session.close()
        return [
            Talhao.reconstituir(
                m.id, m.nome, m.area, m.fazenda_id
            ) for m in modelos
        ]

    def buscar_por_id(self, id: str):
        session = Session()
        m = session.query(TalhaoModel).filter_by(id=id).first()
        session.close()

        if not m:
            return None

        return Talhao.reconstituir(
            m.id, m.nome, m.area, m.fazenda_id
        )

    def atualizar(self, talhao: Talhao):
        session = Session()
        session.query(TalhaoModel).filter_by(id=talhao.id).update({
            "nome": talhao.nome,
            "area": talhao.area
        })
        session.commit()
        session.close()

    def remover(self, id: str) -> bool:
        session = Session()
        linhas = session.query(TalhaoModel).filter_by(id=id).delete()
        session.commit()
        session.close()
        return linhas > 0
