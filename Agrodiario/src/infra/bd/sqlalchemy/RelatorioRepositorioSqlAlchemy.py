from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.dominio.repositorios.RelatorioRepositorio import RelatorioRepositorio
from src.infra.bd.sqlalchemy.models import RelatorioModel

engine = create_engine("sqlite:///agrodiario.db")
Session = sessionmaker(bind=engine)


class RelatorioRepositorioSqlAlchemy(RelatorioRepositorio):

    def salvar(self, relatorio):
        session = Session()
        model = RelatorioModel(
            id=relatorio.id,
            talhao_id=relatorio.talhao_id,
            data=relatorio.data
        )
        session.add(model)
        session.commit()
        session.close()

    def listar(self):
        session = Session()
        modelos = session.query(RelatorioModel).all()
        session.close()
        return modelos

    def remover(self, id: str) -> bool:
        session = Session()
        linhas = session.query(RelatorioModel).filter_by(id=id).delete()
        session.commit()
        session.close()
        return linhas > 0
