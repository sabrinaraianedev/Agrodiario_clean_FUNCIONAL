from flask import Flask
from src.infra.web.flask.routes.routes import routes


def create_app():
    app = Flask(__name__)

    # registra todas as rotas
    app.register_blueprint(routes)

    return app
