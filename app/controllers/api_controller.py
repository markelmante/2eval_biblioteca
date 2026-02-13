from flask import Blueprint, jsonify, request
from app.services.libros_service import *
from app.decorators.auth_decorators import role_required

# definimos el blueprint para la api con su prefijo
api_bp = Blueprint("api", __name__, url_prefix="/api")

@api_bp.route("/libros", methods=["GET"])
def listar(): 
    # sacamos todos los libros y los pasamos a diccionario para el json
    libros = listar_libros()
    return jsonify([l.to_dict() for l in libros])   

@api_bp.route("/libros/disponibles", methods=["GET"])
def listar_disponibles(): 
    # buscamos solo los que no estan prestados ahora mismo
    libros = listar_libros_disponibles()
    return jsonify([l.to_dict() for l in libros])

@api_bp.route("/libros/buscar/<titulo>", methods=["GET"])
def buscar_libro(titulo): 
    # filtramos los libros segun el texto que nos pasen por la url
    libros = buscar_libros(titulo)
    return jsonify([l.to_dict() for l in libros])

@api_bp.route("/libros/socios/prestamos", methods=["GET"])
@role_required('Admin') 
def socios_con_prestamos():
    # pillamos los libros prestados para ver que socio los tiene
    libros_prestados = listar_libros_prestados()
    resultado = []
    for libro in libros_prestados:
        # si el libro tiene socio asignado, lo metemos en la lista final
        if libro.socio:
            resultado.append({
                'nombre_socio': libro.socio.nombre,
                'email_socio': libro.socio.email,
                'libro_prestado': libro.titulo
            })
    return jsonify(resultado)