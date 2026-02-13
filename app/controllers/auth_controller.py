from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from app.forms.login_form import LoginForm
from app.services.auth_service import verificar_credenciales

# rutas para usuarios y login
auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    # si ya esta dentro, lo mandamos al inicio directamente
    if current_user.is_authenticated:
        return redirect(url_for('navigation.inicio'))

    form = LoginForm()
    
    # si el formulario esta bien relleno, miramos si el usuario existe
    if form.validate_on_submit():
        user = verificar_credenciales(form.username.data, form.password.data)
        
        if user:
            # si los datos valen, iniciamos la sesion y avisamos
            login_user(user)
            flash(f"Bienvenido, {user.username}!", "success")
            next_page = request.args.get('next')
            return redirect(next_page or url_for('navigation.inicio'))
        else:
            # si falla algo, lanzamos error
            flash("Usuario o contraseña incorrectos.", "danger")
            
    return render_template("paginas/login.html", form=form)

@auth_bp.route("/logout")
@login_required
def logout():
    # cerramos la sesion y fuera
    logout_user()
    flash("Sesión cerrada correctamente.", "info")
    return redirect(url_for('auth.login'))