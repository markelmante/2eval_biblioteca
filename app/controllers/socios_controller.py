from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.forms.socio_form import SocioForm
from app.forms.socio_busqueda_form import BusquedaSocioForm
from app.services.socios_service import *
from app.decorators.auth_decorators import role_required 

socios_bp = Blueprint("socios", __name__, url_prefix="/socios")

@socios_bp.route("/", methods=["GET", "POST"])
@role_required('Admin')
def listar():
    # gestion de la lista de socios y su buscador
    form = BusquedaSocioForm()
    socios = listar_socios() 
    if form.validate_on_submit() and form.criterio.data:
        socios = buscar_socios(form.criterio.data) 
    return render_template("paginas/socios/socios.html", socios=socios, form=form)

@socios_bp.route("/crear", methods=["GET", "POST"])
@role_required('Admin')
def crear():
    # para dar de alta a socios nuevos
    form = SocioForm()
    if form.validate_on_submit():
        try:
            crear_socio(form.nombre.data, form.email.data)
            flash("Socio creado correctamente.", "success")
            return redirect(url_for("socios.listar"))
        except:
            # si el email ya esta pillado, saltara el error
            flash("Error: El email ya está registrado.", "danger")
    return render_template("paginas/socios/socio_crear.html", form=form)

@socios_bp.route("/editar/<int:id>", methods=["GET", "POST"])
@role_required('Admin')
def editar(id):
    # buscamos al socio y cargamos sus datos en el formulario para cambiar algo
    socio = obtener_socio(id)
    if not socio:
        return redirect(url_for('socios.listar'))
        
    form = SocioForm(obj=socio)
    if form.validate_on_submit():
        editar_socio(id, form.nombre.data, form.email.data)
        flash("Socio actualizado correctamente.", "success")
        return redirect(url_for("socios.listar"))
    return render_template("paginas/socios/socio_editar.html", form=form, socio=socio)

@socios_bp.route("/eliminar/<int:id>", methods=["POST"])
@role_required('Admin')
def eliminar(id):
    # intentamos borrar al socio, pero el servicio chequea si tiene libros antes
    if eliminar_socio(id):
        flash("Socio eliminado correctamente.", "success")
    else:
        flash("Error: No se puede borrar un socio con libros prestados.", "danger")
    return redirect(url_for("socios.listar"))

@socios_bp.route("/con-prestamos")
@role_required('Admin')
def con_prestamos():
    # filtramos los socios para ver solo los que tienen algun libro ahora
    socios = listar_socios_con_libros()
    return render_template("paginas/socios/socios_con_libros.html", socios=socios)