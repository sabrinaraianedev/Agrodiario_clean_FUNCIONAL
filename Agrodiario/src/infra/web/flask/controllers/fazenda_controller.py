from flask import request, jsonify

from src.aplicacao.dto.fazenda.CreateFazendaDTO import CreateFazendaInputDTO
from src.aplicacao.dto.fazenda.UpdateFazendaDTO import UpdateFazendaInputDTO
from src.aplicacao.dto.fazenda.DeleteFazendaDTO import DeleteFazendaInputDTO


class FazendaController:
    def __init__(self, create_uc, update_uc, delete_uc, list_uc):
        self.create_uc = create_uc
        self.update_uc = update_uc
        self.delete_uc = delete_uc
        self.list_uc = list_uc

    def criar(self):
        data = request.get_json()
        dto = CreateFazendaInputDTO(
            nome=data.get("nome"),
            localizacao=data.get("localizacao"),
            area_total=data.get("area_total"),
        )
        output = self.create_uc.execute(dto)
        return jsonify(output.__dict__), 201

    def atualizar(self, fazenda_id):
        data = request.get_json()
        dto = UpdateFazendaInputDTO(
            id=fazenda_id,
            nome=data.get("nome"),
            localizacao=data.get("localizacao"),
            area_total=data.get("area_total"),
        )
        output = self.update_uc.execute(dto)
        return jsonify(output.__dict__), 200

    def deletar(self, fazenda_id):
        dto = DeleteFazendaInputDTO(id=fazenda_id)
        output = self.delete_uc.execute(dto)
        return jsonify(output.__dict__), 200

    def listar(self):
        output = self.list_uc.execute()
        return jsonify([item.__dict__ for item in output]), 200
