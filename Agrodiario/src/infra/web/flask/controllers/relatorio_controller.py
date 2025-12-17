from flask import request, jsonify

from src.aplicacao.usecases.relatorio.CreateRelatorioUseCase import GerarRelatorioUseCase
from src.aplicacao.usecases.relatorio.ListRelatorioUseCase import ListRelatorioUseCase
from src.aplicacao.usecases.relatorio.DeleteRelatorioUseCase import DeleteRelatorioUseCase

from src.aplicacao.dto.relatorio.GerarRelatorioDTO import GerarRelatorioInputDTO
from src.aplicacao.dto.relatorio.DeleteRelatorioDTO import DeleteRelatorioInputDTO


class RelatorioController:
    def __init__(self, gerar_uc, list_uc, delete_uc):
        self.gerar_uc = gerar_uc
        self.list_uc = list_uc
        self.delete_uc = delete_uc

    def gerar(self):
        data = request.json
        dto = GerarRelatorioInputDTO(talhao_id=data["talhao_id"])
        output = self.gerar_uc.execute(dto)
        return jsonify(output.__dict__), 201

    def listar(self):
        output = self.list_uc.execute()
        return jsonify(output.__dict__), 200

    def deletar(self, relatorio_id):
        dto = DeleteRelatorioInputDTO(id=relatorio_id)
        output = self.delete_uc.execute(dto)
        return jsonify(output.__dict__), 200
