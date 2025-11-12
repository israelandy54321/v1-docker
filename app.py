# Importamos la clase Flask desde el módulo flask.
# Esta clase nos permite crear la aplicación web.
from flask import Flask

# Creamos una instancia de la aplicación Flask.
# El parámetro __name__ le dice a Flask dónde está este archivo principal.
# Esto le ayuda a encontrar recursos, plantillas, etc.
app = Flask(__name__)

# Definimos una ruta (endpoint) con el decorador @app.route.
# Cuando el usuario acceda a la URL raíz ('/'),
# Flask ejecutará la función home() que está justo debajo.
@app.route('/')
def home():
    # Esta función devuelve el texto que se mostrará en el navegador
    # cuando se visite la ruta principal.
    return "Hola desde Docker 🐳"

# Este bloque se asegura de que el servidor Flask solo se ejecute
# si este archivo se ejecuta directamente (no si se importa desde otro módulo).
if __name__ == '__main__':
    # Iniciamos el servidor Flask.
    # host='0.0.0.0' permite que se pueda acceder desde fuera del contenedor Docker.
    # port=5000 indica el puerto donde la aplicación escuchará peticiones.
    app.run(host='0.0.0.0', port=5000)
