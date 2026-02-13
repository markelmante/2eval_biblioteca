from app import create_app, db
from app.services.auth_service import crear_usuario_admin_si_no_existe

app = create_app()

if __name__ == '__main__':
    with app.app_context():
        db.create_all() # Crea la base de datos si no existe
        crear_usuario_admin_si_no_existe() # Crea el admin '1234'
    app.run(debug=True)