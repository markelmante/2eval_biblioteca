from app import db

# definimos la tabla libros en la base de datos
class Libro(db.Model):
    __tablename__ = "libros"
    
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)  
    autor = db.Column(db.String(100), nullable=False)
    anio = db.Column(db.Integer, nullable=False)  
    categoria = db.Column(db.String(50), nullable=False) 

    # relacionamos el libro con un socio (clave foranea)
    socio_id = db.Column(db.Integer, db.ForeignKey('socios.id'), nullable=True)
    # esto nos permite acceder al objeto socio desde el libro
    socio = db.relationship('Socio', backref='libros')

    def to_dict(self):
        # convertimos el objeto a diccionario para las respuestas de la api
        return {
            "id": self.id,
            "titulo": self.titulo,
            "autor": self.autor,
            "anio": self.anio,
            "categoria": self.categoria,
            "socio_id": self.socio_id,
        }