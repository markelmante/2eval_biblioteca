from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired, Length, Email

# formulario para los socios, validando que el email sea real
class SocioForm(FlaskForm):
    nombre = StringField("Nombre completo", validators=[DataRequired(), Length(max=100)])
    email = StringField("Correo electrónico", validators=[DataRequired(), Email(), Length(max=100)])
    submit = SubmitField("Guardar Socio")