from flask_wtf import FlaskForm
from wtforms import SelectField, SubmitField
from wtforms.validators import DataRequired

# devolucion de libros
class DevolverLibroForm(FlaskForm):
    libro_id = SelectField("Libro a devolver", coerce=int, validators=[DataRequired()])
    submit = SubmitField("Confirmar Devolución")