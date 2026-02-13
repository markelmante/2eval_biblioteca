from functools import wraps
from flask import flash, redirect, url_for, request
from app.services.libros_service import obtener_libro
from app.services.socios_service import obtener_socio

# con esto validamos que se pueda prestar el libro antes de hacer nada
def validar_prestamo(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # solo comprobamos cuando envian el formulario por POST
        if request.method == "POST":
            libro_id = request.form.get('libro_id')
            socio_id = request.form.get('socio_id')
            
            # miramos si el libro ya lo tiene alguien
            if libro_id:
                libro = obtener_libro(libro_id)
                if libro and libro.socio_id:
                    flash(f"Error: El libro '{libro.titulo}' ya está prestado.", "danger")
                    return redirect(url_for('libros.prestar'))
            
            # miramos si el socio ya tiene algun libro en su casa
            if socio_id:
                socio = obtener_socio(socio_id)
                if socio and socio.libros: 
                    flash(f"Error: El socio {socio.nombre} ya tiene un libro prestado.", "danger")
                    return redirect(url_for('libros.prestar'))
        return f(*args, **kwargs)
    return decorated_function