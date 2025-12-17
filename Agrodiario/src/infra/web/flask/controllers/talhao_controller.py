from flask import request, jsonify

from src.aplicacao.usecases.talhao.CreateTalhaoUseCase import CreateTalhaoUseCase
from src.aplicacao.usecases.talhao.UpdateTalhaoUseCase import UpdateTalhaoUseCase
from src.aplicacao.usecases.talhao.DeleteTalhaoUseCase import DeleteTalhaoUseCase
from src.aplicacao.usecases.talhao.ListTalhaoUseCase import ListTalhaoUseCase

from src.aplicacao.dto.talhao.CreateTalhaoDTO import CreateTalhaoInputDTO
from src.aplicacao.dto.talhao.UpdateTalhaoDTO import UpdateTalhaoInputDTO
from src.aplicacao.dto.talhao.DeleteTalhaoDTO import DeleteTalhaoInputDTO


class TalhaoController:
    def __init__(self, create_uc, update_uc, delete_uc, list_uc):
        self.create_uc = create_uc
        self.update_uc = update_uc
        self.delete_uc = delete_uc
        self.list_uc = list_uc

    def criar(self):
        data = request.json
        dto = CreateTalhaoInputDTO(
            nome=data["nome"],
            area=data["area"],
            fazenda_id=data["fazenda_id"],
        )
        output = self.create_uc.execute(dto)
        return jsonify(output.__dict__), 201

    def atualizar(self, talhao_id):
        data = request.json
        dto = UpdateTalhaoInputDTO(
            id=talhao_id,
            nome=data["nome"],
            area=data["area"],
        )
        output = self.update_uc.execute(dto)
        return jsonify(output.__dict__), 200

    def deletar(self, talhao_id):
        dto = DeleteTalhaoInputDTO(id=talhao_id)
        output = self.delete_uc.execute(dto)
        return jsonify(output.__dict__), 200

    def listar(self):
        output = self.list_uc.execute()
        return jsonify(output.__dict__), 200
