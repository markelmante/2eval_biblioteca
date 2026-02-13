from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.forms.libro_form import LibroForm
from app.forms.libro_prestar_form import PrestarLibroForm
from app.forms.libro_devolver_form import DevolverLibroForm
from app.forms.libro_busqueda_form import BusquedaLibroForm
from app.services.libros_service import *
from app.services.socios_service import listar_socios
from app.decorators.auth_decorators import role_required 
from app.decorators.biblioteca_decorators import validar_prestamo

libros_bp = Blueprint("libros", __name__, url_prefix="/libros")

@libros_bp.route("/", methods=["GET", "POST"]) 
def listar():
    # preparamos el buscador y sacamos la lista de libros
    form = BusquedaLibroForm()
    libros = listar_libros()
    # si buscan algo, filtramos la lista por el titulo
    if form.validate_on_submit() and form.criterio.data:
        libros = buscar_libros(form.criterio.data)
    return render_template("paginas/libros/libros.html", libros=libros, form=form)

@libros_bp.route("/disponibles")
def disponibles():
    # solo mostramos los libros que se pueden prestar ahora
    libros_libres = listar_libros_disponibles() 
    return render_template("paginas/libros/libros_disponibles.html", libros=libros_libres)

@libros_bp.route("/grid")
def grid():
    # vista de cuadricula con todos los libros
    libros = listar_libros()
    return render_template("paginas/libros/librosGrid.html", libros=libros)

@libros_bp.route("/<int:id>", methods=["GET", "POST"])
@role_required('Admin')
def detalle(id):
    # buscamos el libro por su id para ver los detalles o editarlo
    libro = obtener_libro(id)
    if not libro:
        flash("El libro no existe", "danger")
        return redirect(url_for('libros.listar'))

    form = LibroForm(obj=libro)  
    if request.method == "POST" and form.validate_on_submit():
        # guardamos los cambios nuevos en el libro
        editar_libro(libro_id=id, titulo=form.titulo.data, autor=form.autor.data,
                     anio=form.anio.data, categoria=form.categoria.data)
        flash("Libro actualizado correctamente", "success")
        return redirect(url_for('libros.listar'))
    return render_template("paginas/libros/libro_editar.html", form=form, libro=libro)

@libros_bp.route("/crear", methods=["GET", "POST"])
@role_required('Admin')
def crear():
    # formulario para meter un libro nuevo en la base de datos
    form = LibroForm()
    if form.validate_on_submit():
        crear_libro(form.titulo.data, form.autor.data, form.anio.data, form.categoria.data)
        flash("Libro creado correctamente", "success")
        return redirect(url_for("libros.listar"))
    return render_template("paginas/libros/libro_crear.html", form=form)

@libros_bp.route("/prestar", methods=["GET", "POST"])
@role_required('Admin')
@validar_prestamo
def prestar():
    form = PrestarLibroForm()
    # rellenamos los desplegables con libros libres y socios
    form.libro_id.choices = [(l.id, l.titulo) for l in listar_libros_disponibles()]
    form.socio_id.choices = [(s.id, s.nombre) for s in listar_socios()]

    if form.validate_on_submit():
        # si pasa los decoradores, hacemos el prestamo oficial
        prestar_libro_accion(form.libro_id.data, form.socio_id.data)
        flash(f"Libro prestado con éxito.", "success")
        return redirect(url_for('libros.listar'))
    return render_template("paginas/libros/libro_prestar.html", form=form)

@libros_bp.route("/devolver", methods=["GET", "POST"])
@role_required('Admin')
def devolver():
    form = DevolverLibroForm()
    # mostramos solo libros que estan prestados para poder devolverlos
    form.libro_id.choices = [(l.id, f"{l.titulo} ({l.socio.nombre})") for l in listar_libros_prestados()]
    if form.validate_on_submit():
        devolver_libro_accion(form.libro_id.data)
        flash(f"Libro devuelto correctamente.", "success")
        return redirect(url_for('libros.listar'))
    return render_template("paginas/libros/libro_devolver.html", form=form)

@libros_bp.route("/eliminar/<int:id>", methods=["POST"])
@role_required('Admin')
def eliminar(id):
    # miramos si el libro existe y si no lo tiene nadie antes de borrar
    libro = obtener_libro(id) 
    if libro and libro.socio_id is None:
        eliminar_libro(id)
        flash(f"Libro eliminado correctamente.", "success")
    else:
        flash(f"Error: El libro está prestado o no existe.", "danger")
    return redirect(url_for('libros.listar'))