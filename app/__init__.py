from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

db = SQLAlchemy()
login_manager = LoginManager()

def create_app():
    app = Flask(__name__)
    CORS(app)

    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///pyhton.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SECRET_KEY"] = "clave-super-secreta-cambiala"
    app.config["WTF_CSRF_ENABLED"] = True 
    
    db.init_app(app)
    
    # --- CONFIGURACIÓN FLASK-LOGIN ---
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"
    login_manager.login_message = "Por favor, inicia sesión para acceder."
    login_manager.login_message_category = "warning"

    # Importamos el servicio para usarlo en el user_loader
    from app.services.auth_service import obtener_usuario_por_id, crear_usuario_admin_si_no_existe

    @login_manager.user_loader
    def load_user(user_id):
        return obtener_usuario_por_id(user_id)
    # ---------------------------------

    # Registro de Blueprints
    from app.controllers.navigation_controller import navigation_bp
    app.register_blueprint(navigation_bp)
    
    from app.controllers.libros_controller import libros_bp
    app.register_blueprint(libros_bp)
    
    from app.controllers.socios_controller import socios_bp 
    app.register_blueprint(socios_bp)
    
    from app.controllers.api_controller import api_bp
    app.register_blueprint(api_bp)

    from app.controllers.auth_controller import auth_bp
    app.register_blueprint(auth_bp)

    # Inicialización de la BD
    with app.app_context():
        db.create_all()
        # Llamamos a la función del servicio para crear el admin
        crear_usuario_admin_si_no_existe()

    return app