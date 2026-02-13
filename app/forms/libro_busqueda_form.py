from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired

# busqueda de libros
class BusquedaLibroForm(FlaskForm):
    criterio = StringField("Buscar por título", validators=[DataRequired()])
    submit = SubmitField("Buscar")