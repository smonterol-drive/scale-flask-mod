from flask import Flask
import os
from datetime import datetime  # para la fecha

app = Flask(__name__)

@app.route('/')
def hello():
    # Fecha del día
    hoy = datetime.now().strftime("%Y-%m-%d")
    # ID del contenedor (similar a lo que ya tenías)
    hostname = os.uname()[1]
    # Mensaje final: Apellidos y nombre + fecha + hostname
    return f"Segundo Montero Lizano - {hoy} - {hostname}"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
