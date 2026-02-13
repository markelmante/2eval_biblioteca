from flask_wtf import FlaskForm
from wtforms import SelectField, SubmitField
from wtforms.validators import DataRequired

# para prestar usamos desplegables con los ids de libros y socios
class PrestarLibroForm(FlaskForm):
    libro_id = SelectField("Selecciona el Libro", coerce=int, validators=[DataRequired()])
    socio_id = SelectField("Selecciona el Socio", coerce=int, validators=[DataRequired()])
    submit = SubmitField("Realizar Préstamo")