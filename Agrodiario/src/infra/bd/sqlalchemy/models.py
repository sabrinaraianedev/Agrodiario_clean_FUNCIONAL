from sqlalchemy import Column, Integer, String, Numeric, ForeignKey, Text, TIMESTAMP
from src.infra.bd.sqlalchemy.database import Base
from src.dominio.entities.Fazenda import Fazenda


class FazendaModel(Base):
    __tablename__ = "fazenda"

    id = Column(Integer, primary_key=True)
    nome = Column(String(255), nullable=False)
    proprietario = Column(String(255), nullable=True)
    localizacao = Column(String(255))
    area_total = Column(Numeric)

    def to_entity(self):
        return Fazenda.criar(
            nome=self.nome,
            localizacao=self.localizacao,
            area_total=float(self.area_total),
        )


class TalhaoModel(Base):
    __tablename__ = "talhao"

    id = Column(Integer, primary_key=True)
    nome = Column(String(100), nullable=False)
    area = Column(Numeric)
    fazenda_id = Column(Integer, ForeignKey("fazenda.id"), nullable=False)


class RelatorioDiarioModel(Base):
    __tablename__ = "relatoriodiario"

    id = Column(Integer, primary_key=True)
    data_registro = Column(TIMESTAMP(timezone=True), nullable=False)
    talhao_id = Column(Integer, ForeignKey("talhao.id"), nullable=False)


class PodaModel(Base):
    __tablename__ = "poda"

    id = Column(Integer, primary_key=True)
    tipo = Column(String(255), nullable=False)
    relatorio_id = Column(Integer, ForeignKey("relatoriodiario.id"), nullable=False)


class AdubacaoModel(Base):
    __tablename__ = "adubacao"

    id = Column(Integer, primary_key=True)
    tipo_adubacao = Column(String(255), nullable=False)
    tipo_adubo = Column(String(255), nullable=False)
    relatorio_id = Column(Integer, ForeignKey("relatoriodiario.id"), nullable=False)


class ControleErvasModel(Base):
    __tablename__ = "controleervas"

    id = Column(Integer, primary_key=True)
    tipo = Column(String(255), nullable=False)
    relatorio_id = Column(Integer, ForeignKey("relatoriodiario.id"), nullable=False)


class PreparacaoSoloModel(Base):
    __tablename__ = "preparacaosolo"

    id = Column(Integer, primary_key=True)
    observacoes = Column(Text)
    relatorio_id = Column(Integer, ForeignKey("relatoriodiario.id"), nullable=False)
