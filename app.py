from flask import Flask, jsonify, request
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

# "Banco de dados" em memória (para avaliação)
relatorios = {}
contador_id = 1


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200


@app.route("/relatorios", methods=["POST"])
def criar_relatorio():
    global contador_id

    dados = request.get_json()

    if not dados:
        return jsonify({"erro": "JSON inválido"}), 400

    relatorio = {
        "id": contador_id,
        "nomeFazenda": dados.get("nomeFazenda"),
        "proprietario": dados.get("proprietario"),
        "localizacao": dados.get("localizacao"),
        "talhao": dados.get("talhao")
    }

    relatorios[contador_id] = relatorio
    contador_id += 1

    return jsonify(relatorio), 201


@app.route("/relatorios/<int:relatorio_id>", methods=["GET"])
def buscar_relatorio(relatorio_id):
    relatorio = relatorios.get(relatorio_id)

    if not relatorio:
        return jsonify({"erro": "Relatório não encontrado"}), 404

    return jsonify(relatorio), 200


@app.route("/relatorios/<int:relatorio_id>", methods=["DELETE"])
def deletar_relatorio(relatorio_id):
    if relatorio_id not in relatorios:
        return jsonify({"erro": "Relatório não encontrado"}), 404

    del relatorios[relatorio_id]
    return jsonify({"mensagem": "Relatório removido com sucesso"}), 200


if __name__ == "__main__":
    app.run(debug=True)
