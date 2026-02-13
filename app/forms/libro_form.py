from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SubmitField
from wtforms.validators import DataRequired, Length, NumberRange

# formulario para crear o editar libros con sus validaciones
class LibroForm(FlaskForm):
    titulo = StringField("Título", validators=[DataRequired(message="El título es obligatorio"), Length(max=200)])
    autor = StringField("Autor", validators=[DataRequired(), Length(max=100)])
    # limitamos el año para que no pongan cosas raras
    anio = IntegerField("Año de publicación", validators=[
        DataRequired(message="Introduce un año válido"),
        NumberRange(min=0, max=2026, message="Año fuera de rango")
    ])
    categoria = StringField("Categoría", validators=[DataRequired(message="La categoría es obligatoria"), Length(max=50)])
    submit = SubmitField("Guardar Libro")