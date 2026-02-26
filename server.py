from flask import Flask, render_template, request
from conexion_sql import save_car, read_car

app = Flask(__name__)

@app.route ("/")
def home():
    return render_template ("index.html")

@app.route("/registrar")
def registrar ():
    return render_template ("registrar.html")

@app.route("/consultar")
def consultar ():
    return render_template ("consultar.html")

@app.route("/registrar_car", methods=["post"])
def registrar_car():
    modelo = request.form.get("modelo")
    serie = request.form.get("serie")
    marca = request.form.get("marca")
    color = request.form.get("color")
    valor = request.form.get("valor")
    save_car(modelo, serie, marca, color, valor)
    return "Registro exitoso</h1>"

@app.route("/consultar_car", methods=["post"])
def consultar_car():
    serie = request.form.get("serie")
    data = read_car(serie)
    return f"<h1 style=color:blue >El carro es {data}</h1>"

if __name__ == "__main__":
    print ("Servidor iniciado")
    app.run(port=8000, debug=True)