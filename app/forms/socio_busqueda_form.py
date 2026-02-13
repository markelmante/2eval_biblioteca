from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired

# busqueda de socios
class BusquedaSocioForm(FlaskForm):
    criterio = StringField("Buscar por nombre o email", validators=[DataRequired()])
    submit = SubmitField("Buscar")