
from flask import Flask, render_template, request

app = Flask(__name__)


# FUNCION PARA CALCULAR LA COMPRA DE PINTURAS
def calcular_compra(nombre, edad, cantidad):

    precio_tarros = 9000
    total = cantidad * precio_tarros

    if edad >= 18 and edad <= 30:
        descuento = total * 0.15

    elif edad > 30:
        descuento = total * 0.25

    else:
        descuento = 0

    total_pagar = total - descuento

    return total, descuento, total_pagar


# FUNCION PARA VALIDAR USUARIOS
def validar_usuario(usuario, password):

    usuarios = {
        "juan": {"password": "admin", "rol": "administrador"},
        "pepe": {"password": "user", "rol": "usuario"}
    }

    if usuario in usuarios:
        if usuarios[usuario]["password"] == password:
            return f"Bienvenido {usuarios[usuario]['rol']} {usuario}"

    return "Usuario o contraseña incorrectos"


# PAGINA PRINCIPAL
@app.route("/")
def inicio():
    return render_template("index.html")


# EJERCICIO 1: CALCULO DE COMPRAS
@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():

    resultado = None
    error = None

    if request.method == "POST":
        try:
            nombre = request.form["nombre"].strip()
            edad = int(request.form["edad"])
            cantidad = int(request.form["cantidad"])

            if not nombre:
                raise ValueError("Debes ingresar tu nombre.")

            if edad < 0:
                raise ValueError("La edad no puede ser negativa.")

            if cantidad <= 0:
                raise ValueError("Debes ingresar una cantidad mayor a cero.")

            total, descuento, total_pagar = calcular_compra(
                nombre, edad, cantidad
            )

            resultado = {
                "nombre": nombre,
                "total": total,
                "descuento": descuento,
                "total_pagar": total_pagar
            }

        except ValueError as e:
            error = str(e)

    return render_template(
        "ejercicio1.html",
        resultado=resultado,
        error=error
    )


# EJERCICIO 2: INICIO DE SESION
@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():

    mensaje = None

    if request.method == "POST":
        usuario = request.form["usuario"].strip().lower()
        password = request.form["password"]

        mensaje = validar_usuario(usuario, password)

    return render_template(
        "ejercicio2.html",
        mensaje=mensaje
    )


# INICIAR APLICACION
if __name__ == "__main__":
    app.run(debug=True)
