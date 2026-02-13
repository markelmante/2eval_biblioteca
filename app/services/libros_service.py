from app import db
from app.models.libro import Libro

# todas las consultas relacionadas con los libros
def listar_libros():
    return Libro.query.all()

def buscar_libros(criterio):
    # buscamos por titulo sin importar mayusculas
    return Libro.query.filter(Libro.titulo.ilike(f"%{criterio}%")).all()

def listar_libros_disponibles():
    return Libro.query.filter_by(socio_id=None).all()

def listar_libros_prestados():
    return Libro.query.filter(Libro.socio_id != None).all()

def obtener_libro(id):
    return Libro.query.get(id)

def crear_libro(titulo, autor, anio, categoria):
    libro = Libro(titulo=titulo, autor=autor, anio=anio, categoria=categoria)
    db.session.add(libro)
    db.session.commit()
    return libro

def editar_libro(libro_id, titulo=None, autor=None, anio=None, categoria=None):
    # actualizamos solo los campos que nos pasen
    libro = obtener_libro(libro_id)
    if not libro: return None
    if titulo is not None: libro.titulo = titulo
    if autor is not None: libro.autor = autor
    if anio is not None: libro.anio = anio
    if categoria is not None: libro.categoria = categoria
    db.session.commit()
    return libro

def eliminar_libro(id):
    libro = obtener_libro(id)
    if libro:
        db.session.delete(libro)
        db.session.commit()
        return True
    return False

def prestar_libro_accion(libro_id, socio_id):
    # asignamos el id del socio al libro para marcarlo como prestado
    libro = obtener_libro(libro_id)
    if libro:
        libro.socio_id = socio_id
        db.session.commit()
        return libro
    return None

def devolver_libro_accion(libro_id):
    # quitamos el socio del libro para dejarlo libre
    libro = obtener_libro(libro_id)
    if libro:
        libro.socio_id = None
        db.session.commit()
        return libro
    return None