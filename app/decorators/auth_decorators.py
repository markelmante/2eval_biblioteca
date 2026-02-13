from functools import wraps
from flask import flash, redirect, url_for
from flask_login import current_user

# este decorador sirve para que solo entren los que tienen permiso
def role_required(role):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            # primero miramos si el usuario ha hecho login
            if not current_user.is_authenticated:
                flash("Debes iniciar sesión para acceder.", "warning")
                return redirect(url_for('auth.login'))
            
            # luego chequeamos si su rol coincide con el que pedimos
            if current_user.rol != role:
                flash(f"Acceso denegado: Se requiere rol de {role}.", "danger")
                return redirect(url_for('navigation.inicio'))
            
            # si todo esta ok, le dejamos pasar a la funcion
            return f(*args, **kwargs)
        return decorated_function
    return decorator