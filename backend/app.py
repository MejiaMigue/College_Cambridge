# /backend/app.py
from flask import Flask
from flask_cors import CORS # Importa la extensión CORS
from models import db
from config import Config

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    CORS(app) # Habilita CORS para toda la aplicación

    # Importar y registrar las rutas
    from routes import main
    app.register_blueprint(main)

    return app

if __name__ == '__main__':
    app = create_app()
    with app.app_context():
        db.create_all() # Crea las tablas si no existen
    app.run(debug=True)