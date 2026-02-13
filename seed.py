from app import create_app, db
from app.models.libro import Libro
from app.models.socio import Socio

app = create_app()

def cargar_datos():
    with app.app_context():
        print("🧹 Borrando base de datos antigua...")
        db.drop_all()
        db.create_all()

        print("👥 Creando 15 socios...")
        socios = [
            Socio(nombre="Carlos Alberto", email="carlos@email.com"),
            Socio(nombre="Elena Nito", email="elena@email.com"),
            Socio(nombre="Pablo Marín", email="pablo@email.com"),
            Socio(nombre="Lucía Fer", email="lucia@email.com"),
            Socio(nombre="Marcos Tato", email="marcos@email.com"),
            Socio(nombre="Sara Cono", email="sara@email.com"),
            Socio(nombre="Javier Leto", email="javier@email.com"),
            Socio(nombre="Nora Gale", email="nora@email.com"),
            Socio(nombre="Tomás Turbado", email="tomas@email.com"),
            Socio(nombre="Irene Carro", email="irene@email.com"),
            Socio(nombre="David Maza", email="david@email.com"),
            Socio(nombre="Julia Lito", email="julia@email.com"),
            Socio(nombre="Raúl Guti", email="raul@email.com"),
            Socio(nombre="Sofía Ruso", email="sofia@email.com"),
            Socio(nombre="Óscar Wilde", email="oscar@email.com")
        ]
        db.session.add_all(socios)
        db.session.commit() # Guardamos para tener IDs para los préstamos

        print("📚 Creando 5 libros...")
        libros = [
            Libro(titulo="Cien años de soledad", autor="García Márquez", anio=1967, categoria="Novela"),
            Libro(titulo="1984", autor="George Orwell", anio=1949, categoria="Distopía", socio_id=socios[0].id),
            Libro(titulo="El principito", autor="Saint-Exupéry", anio=1943, categoria="Infantil"),
            Libro(titulo="Don Quijote", autor="Cervantes", anio=1605, categoria="Clásico", socio_id=socios[2].id),
            Libro(titulo="Rayuela", autor="Cortázar", anio=1963, categoria="Novela")
        ]
        db.session.add_all(libros)
        db.session.commit()

        print("✅ ¡Éxito! Base de datos lista con 15 socios y 5 libros.")

if __name__ == "__main__":
    cargar_datos()
