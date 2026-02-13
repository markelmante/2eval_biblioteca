from app import db
from flask_login import UserMixin

# modelo para el sistema de login usando UserMixin de flask-login
class Usuario(db.Model, UserMixin):
    __tablename__ = "usuarios"
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False) 
    rol = db.Column(db.String(20), default='user')