from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.dominio.repositorios.AtividadeRepositorio import AtividadeRepositorio
from src.infra.bd.sqlalchemy.models import AtividadeModel

engine = create_engine("sqlite:///agrodiario.db")
Session = sessionmaker(bind=engine)


class AtividadeRepositorioSqlAlchemy(AtividadeRepositorio):

    def salvar(self, atividade):
        session = Session()
        model = AtividadeModel(
            id=atividade.id,
            tipo=atividade.__class__.__name__,
            data=atividade.data,
            talhao_id=atividade.talhao_id,
            detalhe_1=str(getattr(atividade, "tipo", "")),
            detalhe_2=str(getattr(atividade, "adubo", ""))
        )
        session.add(model)
        session.commit()
        session.close()

    def listar(self):
        session = Session()
        modelos = session.query(AtividadeModel).all()
        session.close()
        return modelos

    def listar_por_talhao(self, talhao_id: str):
        session = Session()
        modelos = session.query(AtividadeModel).filter_by(
            talhao_id=talhao_id
        ).all()
        session.close()
        return modelos

    def remover(self, id: str) -> bool:
        session = Session()
        linhas = session.query(AtividadeModel).filter_by(id=id).delete()
        session.commit()
        session.close()
        return linhas > 0
