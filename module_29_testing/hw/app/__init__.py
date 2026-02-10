from flask import Flask
from .extensions import db
from .routes import api

def create_app(config_object="config.Config"):
    app = Flask(__name__)
    app.config.from_object(config_object)

    db.init_app(app)

    app.register_blueprint(api)

    with app.app_context():
        db.create_all()

    return app
