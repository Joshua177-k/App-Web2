from flask import Flask, render_template, request
from datetime import datetime
import random
from db import guardar_inscripcion, cupos_disponibles, hay_cupos, total_inscritos



app = Flask(__name__)

@app.route('/')
def index():
    return render_template(
    "index.html",
    total=total_inscritos()
)

@app.route('/confirmacion', methods=['POST'])
def confirmacion():

    nombre = request.form['nombre']
    edad = request.form['edad']
    acudiente = request.form['acudiente']
    telefono = request.form['telefono']
    categoria = request.form['categoria']
    if not hay_cupos(categoria):

        return f"""
        <h1 style='color:red; text-align:center; margin-top:100px;'>

        ❌ No hay cupos disponibles para {categoria}

        </h1>

        <div style='text-align:center;'>

            <a href='/inscripcion'>
                <button style='padding:15px; font-size:18px;'>

                    Volver al formulario

                </button>
            </a>

        </div>
        """
    horario = request.form['horario']

    guardar_inscripcion(
    nombre,
    edad,
    acudiente,
    telefono,
    categoria,
    horario
    )

    precios = {
        "Sub-8": "50 USD",
        "Sub-12": "70 USD",
        "Sub-16": "90 USD"
    }

    precio = precios[categoria]

    fecha = datetime.now().strftime("%d/%m/%Y")
    hora = datetime.now().strftime("%I:%M %p")

    numero_inscripcion = random.randint(100000,999999)

    return render_template(
        "confirmacion.html",
        nombre=nombre,
        edad=edad,
        acudiente=acudiente,
        telefono=telefono,
        categoria=categoria,
        horario=horario,
        precio=precio,
        fecha=fecha,
        hora=hora,
        numero=numero_inscripcion,
        inicio="4 de agosto de 2026"
    )

@app.route('/inscripcion')
def inscripcion():
    sub8 = cupos_disponibles("Sub-8")
    sub12 = cupos_disponibles("Sub-12")
    sub16 = cupos_disponibles("Sub-16")

    return render_template(
        "inscripcion.html",
        cupo_sub8=sub8,
        cupo_sub12=sub12,
        cupo_sub16=sub16
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
    