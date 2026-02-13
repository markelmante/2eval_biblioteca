from app import db
from app.models.socio import Socio

# gestion de los socios en la base de datos
def listar_socios():
    return Socio.query.all()

def obtener_socio(id):
    return Socio.query.get(id)

def crear_socio(nombre, email):
    nuevo_socio = Socio(nombre=nombre, email=email)
    db.session.add(nuevo_socio)
    db.session.commit()
    return nuevo_socio

def editar_socio(id, nombre, email):
    socio = obtener_socio(id)
    if socio:
        socio.nombre = nombre
        socio.email = email
        db.session.commit()
        return socio
    return None

def eliminar_socio(id):
    socio = obtener_socio(id)
    # si el socio todavia tiene libros, no dejamos borrarlo (R15)
    if socio and socio.libros:
        return False
        
    if socio:
        db.session.delete(socio)
        db.session.commit()
        return True
    return False

def buscar_socios(criterio):
    # buscamos coincidencia en nombre o email
    return Socio.query.filter(
        (Socio.nombre.ilike(f"%{criterio}%")) | 
        (Socio.email.ilike(f"%{criterio}%"))
    ).all()

def listar_socios_con_libros():
    # hacemos un join para traer solo a los socios que tienen libros relacionados
    return Socio.query.join(Socio.libros).all()