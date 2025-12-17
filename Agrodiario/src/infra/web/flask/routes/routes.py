from flask import Blueprint

from src.infra.web.flask.controllers.fazenda_controller import FazendaController

from src.infra.bd.sqlalchemy.FazendaRepositorioSqlAlchemy import (
    FazendaRepositorioSqlAlchemy,
)

from src.aplicacao.usecases.fazenda.CreateFazendaUseCase import CreateFazendaUseCase
from src.aplicacao.usecases.fazenda.UpdateFazendaUseCase import UpdateFazendaUseCase
from src.aplicacao.usecases.fazenda.DeleteFazendaUseCase import DeleteFazendaUseCase
from src.aplicacao.usecases.fazenda.ListFazendaUseCase import ListFazendaUseCase


routes = Blueprint("api", __name__)

fazenda_repo = FazendaRepositorioSqlAlchemy()

fazenda_controller = FazendaController(
    CreateFazendaUseCase(fazenda_repo),
    UpdateFazendaUseCase(fazenda_repo),
    DeleteFazendaUseCase(fazenda_repo),
    ListFazendaUseCase(fazenda_repo),
)

routes.route("/fazendas", methods=["POST"])(fazenda_controller.criar)
routes.route("/fazendas", methods=["GET"])(fazenda_controller.listar)
routes.route("/fazendas/<fazenda_id>", methods=["PUT"])(fazenda_controller.atualizar)
routes.route("/fazendas/<fazenda_id>", methods=["DELETE"])(fazenda_controller.deletar)


# UseCases Fazenda
from src.aplicacao.usecases.fazenda.CreateFazendaUseCase import CreateFazendaUseCase
from src.aplicacao.usecases.fazenda.UpdateFazendaUseCase import UpdateFazendaUseCase
from src.aplicacao.usecases.fazenda.DeleteFazendaUseCase import DeleteFazendaUseCase
from src.aplicacao.usecases.fazenda.ListFazendaUseCase import ListFazendaUseCase

# UseCases Talhão
from src.aplicacao.usecases.talhao.CreateTalhaoUseCase import CreateTalhaoUseCase
from src.aplicacao.usecases.talhao.UpdateTalhaoUseCase import UpdateTalhaoUseCase
from src.aplicacao.usecases.talhao.DeleteTalhaoUseCase import DeleteTalhaoUseCase
from src.aplicacao.usecases.talhao.ListTalhaoUseCase import ListTalhaoUseCase

# UseCases Atividades
from src.aplicacao.usecases.atividades.RegistrarPodaUseCase import RegistrarPodaUseCase
from src.aplicacao.usecases.atividades.RegistrarAdubacaoUseCase import RegistrarAdubacaoUseCase
from src.aplicacao.usecases.atividades.RegistrarLimpezaUseCase import RegistrarLimpezaUseCase
from src.aplicacao.usecases.atividades.RegistrarPreparacaoSoloUseCase import RegistrarPreparacaoSoloUseCase
from src.aplicacao.usecases.atividades.DeleteAtividadeUseCase import DeleteAtividadeUseCase
from src.aplicacao.usecases.atividades.ListAtividadesUseCase import ListAtividadesUseCase

# UseCases Relatório
from src.aplicacao.usecases.relatorio.GerarRelatorioUseCase import GerarRelatorioUseCase
from src.aplicacao.usecases.relatorio.ListRelatorioUseCase import ListRelatorioUseCase
from src.aplicacao.usecases.relatorio.DeleteRelatorioUseCase import DeleteRelatorioUseCase


routes = Blueprint("api", __name__)

# =========================
# REPOSITÓRIOS
# =========================
fazenda_repo = FazendaRepositorioSqlAlchemy()
talhao_repo = TalhaoRepositorioSqlAlchemy()
atividade_repo = AtividadeRepositorioSqlAlchemy()
relatorio_repo = RelatorioRepositorioSqlAlchemy()

# =========================
# CONTROLLERS
# =========================
fazenda_controller = FazendaController(
    CreateFazendaUseCase(fazenda_repo),
    UpdateFazendaUseCase(fazenda_repo),
    DeleteFazendaUseCase(fazenda_repo),
    ListFazendaUseCase(fazenda_repo),
)

talhao_controller = TalhaoController(
    CreateTalhaoUseCase(talhao_repo),
    UpdateTalhaoUseCase(talhao_repo),
    DeleteTalhaoUseCase(talhao_repo),
    ListTalhaoUseCase(talhao_repo),
)

atividade_controller = AtividadeController(
    RegistrarPodaUseCase(atividade_repo),
    RegistrarAdubacaoUseCase(atividade_repo),
    RegistrarLimpezaUseCase(atividade_repo),
    RegistrarPreparacaoSoloUseCase(atividade_repo),
    DeleteAtividadeUseCase(atividade_repo),
    ListAtividadesUseCase(atividade_repo),
)

relatorio_controller = RelatorioController(
    GerarRelatorioUseCase(atividade_repo, relatorio_repo),
    ListRelatorioUseCase(relatorio_repo),
    DeleteRelatorioUseCase(relatorio_repo),
)

# =========================
# ROTAS FAZENDA
# =========================
routes.route("/fazendas", methods=["POST"])(fazenda_controller.criar)
routes.route("/fazendas", methods=["GET"])(fazenda_controller.listar)
routes.route("/fazendas/<id>", methods=["PUT"])(fazenda_controller.atualizar)
routes.route("/fazendas/<id>", methods=["DELETE"])(fazenda_controller.deletar)

# =========================
# ROTAS TALHÃO
# =========================
routes.route("/talhoes", methods=["POST"])(talhao_controller.criar)
routes.route("/talhoes", methods=["GET"])(talhao_controller.listar)
routes.route("/talhoes/<id>", methods=["PUT"])(talhao_controller.atualizar)
routes.route("/talhoes/<id>", methods=["DELETE"])(talhao_controller.deletar)

# =========================
# ROTAS ATIVIDADES (TUDO AQUI)
# =========================
routes.route("/atividades/poda", methods=["POST"])(atividade_controller.registrar_poda)
routes.route("/atividades/adubacao", methods=["POST"])(atividade_controller.registrar_adubacao)
routes.route("/atividades/limpeza", methods=["POST"])(atividade_controller.registrar_limpeza)
routes.route("/atividades/preparacao-solo", methods=["POST"])(atividade_controller.registrar_preparacao_solo)

routes.route("/atividades", methods=["GET"])(atividade_controller.listar)
routes.route("/atividades/<id>", methods=["DELETE"])(atividade_controller.deletar)

# =========================
# ROTAS RELATÓRIO
# =========================
routes.route("/relatorios", methods=["POST"])(relatorio_controller.gerar)
routes.route("/relatorios", methods=["GET"])(relatorio_controller.listar)
routes.route("/relatorios/<id>", methods=["DELETE"])(relatorio_controller.deletar)
