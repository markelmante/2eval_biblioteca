from app import db
from app.models.usuario import Usuario
from werkzeug.security import generate_password_hash, check_password_hash

# funciones para gestionar usuarios y seguridad
def obtener_usuario_por_username(username):
    return Usuario.query.filter_by(username=username).first()

def obtener_usuario_por_id(id):
    return Usuario.query.get(int(id))

def verificar_credenciales(username, password_plano):
    # buscamos al usuario y comparamos el hash de la contraseña
    usuario = obtener_usuario_por_username(username)
    if usuario and check_password_hash(usuario.password_hash, password_plano):
        return usuario
    return None

def crear_usuario_admin_si_no_existe():
    # funcion para que siempre haya un admin al arrancar la app
    admin = obtener_usuario_por_username('admin')
    if not admin:
        print("Creando usuario administrador por defecto...")
        pass_encriptada = generate_password_hash('1234')
        nuevo_admin = Usuario(username='admin', password_hash=pass_encriptada, rol='Admin')
        
        db.session.add(nuevo_admin)
        db.session.commit()
        print("Usuario 'admin' creado con contraseña '1234'")