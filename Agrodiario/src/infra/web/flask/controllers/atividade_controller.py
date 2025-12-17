from flask import request, jsonify

from src.aplicacao.usecases.atividades.RegistrarPodaUseCase import RegistrarPodaUseCase
from src.aplicacao.usecases.atividades.RegistrarAdubacaoUseCase import RegistrarAdubacaoUseCase
from src.aplicacao.usecases.atividades.RegistrarLimpezaUseCase import RegistrarLimpezaUseCase
from src.aplicacao.usecases.atividades.RegistrarPreparacaoSoloUseCase import RegistrarPreparacaoSoloUseCase
from src.aplicacao.usecases.atividades.DeleteAtividadeUseCase import DeleteAtividadeUseCase
from src.aplicacao.usecases.atividades.ListAtividadeUseCase import ListAtividadeUseCase

from src.aplicacao.dto.atividades.RegistrarPodaDTO import RegistrarPodaInputDTO
from src.aplicacao.dto.atividades.RegistrarAdubacaoDTO import RegistrarAdubacaoInputDTO
from src.aplicacao.dto.atividades.RegistrarLimpezaDTO import RegistrarLimpezaInputDTO
from src.aplicacao.dto.atividades.RegistrarPreparacaoSoloDTO import RegistrarPreparacaoSoloInputDTO
from src.aplicacao.dto.atividades.DeleteAtividadeDTO import DeleteAtividadeInputDTO


class AtividadeController:

    def __init__(
        self,
        registrar_poda_uc: RegistrarPodaUseCase,
        registrar_adubacao_uc: RegistrarAdubacaoUseCase,
        registrar_limpeza_uc: RegistrarLimpezaUseCase,
        registrar_preparo_uc: RegistrarPreparacaoSoloUseCase,
        delete_uc: DeleteAtividadeUseCase,
        list_uc: ListAtividadesUseCase,
    ):
        self.registrar_poda_uc = registrar_poda_uc
        self.registrar_adubacao_uc = registrar_adubacao_uc
        self.registrar_limpeza_uc = registrar_limpeza_uc
        self.registrar_preparo_uc = registrar_preparo_uc
        self.delete_uc = delete_uc
        self.list_uc = list_uc

    # 🔵 REGISTRAR PODA
    def registrar_poda(self):
        data = request.json

        dto = RegistrarPodaInputDTO(
            data=data["data"],
            talhao_id=data["talhao_id"],
            tipo=data["tipo"],
        )

        output = self.registrar_poda_uc.execute(dto)
        return jsonify(output.__dict__), 201

    # 🔵 REGISTRAR ADUBAÇÃO
    def registrar_adubacao(self):
        data = request.json

        dto = RegistrarAdubacaoInputDTO(
            data=data["data"],
            talhao_id=data["talhao_id"],
            tipo=data["tipo"],
            adubo=data["adubo"],
        )

        output = self.registrar_adubacao_uc.execute(dto)
        return jsonify(output.__dict__), 201

    # 🔵 REGISTRAR LIMPEZA
    def registrar_limpeza(self):
        data = request.json

        dto = RegistrarLimpezaInputDTO(
            data=data["data"],
            talhao_id=data["talhao_id"],
        )

        output = self.registrar_limpeza_uc.execute(dto)
        return jsonify(output.__dict__), 201

    # 🔵 REGISTRAR PREPARAÇÃO DO SOLO
    def registrar_preparacao_solo(self):
        data = request.json

        dto = RegistrarPreparacaoSoloInputDTO(
            data=data["data"],
            talhao_id=data["talhao_id"],
            metodo=data["metodo"],
        )

        output = self.registrar_preparo_uc.execute(dto)
        return jsonify(output.__dict__), 201

    # ❌ DELETE ATIVIDADE
    def deletar(self, atividade_id):
        dto = DeleteAtividadeInputDTO(id=atividade_id)
        output = self.delete_uc.execute(dto)
        return jsonify(output.__dict__), 200

    # 📄 LISTAR ATIVIDADES
    def listar(self):
        output = self.list_uc.execute()
        return jsonify(output.__dict__), 200
