from app import db

# definimos la tabla de los socios
class Socio(db.Model):
    __tablename__ = "socios"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    
    def to_dict(self):
        # miramos si el socio tiene algun libro en la lista de prestamos
        titulo_libro = self.libros[0].titulo if self.libros else None
        
        return {
            "id": self.id,
            "nombre": self.nombre,
            "email": self.email,
            "libro_prestado": titulo_libro
        }