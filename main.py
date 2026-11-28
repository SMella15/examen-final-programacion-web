from secrets import token_hex

from flask import Flask, render_template, request, session

app = Flask(__name__)
# Flask usa esta clave para conservar el comprobante durante la sesión.
app.secret_key = token_hex(32)

PRECIO_TARRO = 9000


def calcular_compra(nombre, edad, cantidad):
    total = cantidad * PRECIO_TARRO

    if edad < 18:
        porcentaje = 0
    elif edad <= 30:
        porcentaje = 15
    else:
        porcentaje = 25

    descuento = total * porcentaje // 100
    total_pagar = total - descuento

    return {
        "nombre": nombre,
        "edad": edad,
        "cantidad": cantidad,
        "porcentaje": porcentaje,
        "total": formato_pesos(total),
        "descuento": formato_pesos(descuento),
        "total_pagar": formato_pesos(total_pagar),
    }


def formato_pesos(monto):
    return f"${monto:,}".replace(",", ".")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    nombre = ""
    edad = ""
    cantidad = ""
    error = ""
    compra = None

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        edad = request.form.get("edad", "").strip()
        cantidad = request.form.get("cantidad", "").strip()

        if not nombre or len(nombre) > 80:
            error = "Ingresa un nombre de hasta 80 caracteres."
        else:
            try:
                edad_numero = int(edad)
                cantidad_numero = int(cantidad)
            except ValueError:
                error = "La edad y la cantidad deben ser números enteros."
            else:
                if edad_numero < 0 or cantidad_numero < 1:
                    error = "Ingresa una edad válida y al menos un tarro."
                else:
                    compra = calcular_compra(nombre, edad_numero, cantidad_numero)
                    session["compra"] = compra

    return render_template(
        "compra.html",
        nombre=nombre,
        edad=edad,
        cantidad=cantidad,
        error=error,
        compra=compra,
    )


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    usuario = ""
    mensaje = ""
    valido = False

    if request.method == "POST":
        usuario = request.form.get("usuario", "").strip()
        contrasena = request.form.get("contrasena", "")

        if usuario == "juan" and contrasena == "admin":
            mensaje = "Bienvenido administrador juan"
            valido = True
        elif usuario == "pepe" and contrasena == "user":
            mensaje = "Bienvenido usuario pepe"
            valido = True
        else:
            mensaje = "Usuario o contraseña incorrectos"

    return render_template(
        "login.html", usuario=usuario, mensaje=mensaje, valido=valido
    )


@app.route("/comprobante")
def comprobante():
    return render_template("comprobante.html", compra=session.get("compra"))


if __name__ == "__main__":
    app.run()
