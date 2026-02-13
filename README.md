GESTION DE BIBLIOTECA


Como ponerlo en marcha
Para ejecutar el proyecto por primera vez.

Situarse en la carpeta raiz del proyecto.
Crear el entorno virtual:

python -m venv venv

Instalar las librerias:

pip install -r requirements.txt

Limpiar y rellenar la base de datos:

python seed.py

Lanzar la aplicacion:

python run.py

usuario: admin

Contraseña: 1234

Estructura del proyecto
El codigo esta organizado siguiendo el patron MVC (Modelo-Vista-Controlador) con una capa de Servicios:

/app:

/controllers: Definicion de rutas (libros, socios, api y auth).

/models: Las tablas de la base de datos y sus relaciones.

/services: Funciones para separar las consultas a la base de datos de las rutas.

/forms: Formularios con Flask-WTF y sus validaciones.

/decorators: Decorador para verificar rol, y para validar prestamo.

/templates: Interfaz visual organizada por carpetas:

    /componentes: Fragmentos reutilizables como libro_form.html y socio_form.html.

    /paginas: Vistas.

    base.html: Plantilla de la web.

/instance: Contiene el archivo de la base de datos pyhton.db.

Decoradores 
    @validar_prestamo: Antes de prestar, mira si el libro esta libre y si el socio no tiene ya un libro en su poder.

    @role_required('Admin'): Protege las rutas de gestion de administrador.

Consultas API (JSON)
La API gestiona las siguientes rutas para devolver datos en formato JSON:

Listado completo: /api/libros

Solo disponibles: /api/libros/disponibles

Busqueda: /api/libros/buscar/<titulo>

Socios con prestamos: /api/libros/socios/prestamos.  Tengo que cumplir esos apartados

Posibles Mejoras Futuras

Fechas de devolución: Que el sistema te avise si un socio se está pasando de la fecha para devolver el libro.

Panel de usuario: Que los socios puedan ver qué libros han tenido prestados en el pasado.