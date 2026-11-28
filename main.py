# ============================================================
#  Examen Programación Web - Aplicación con Flask
#  Alumno: Héctor Enrique Tapia Huaiquil
# ============================================================

from flask import Flask, render_template, request

app = Flask(__name__)

# ---------- Datos fijos del programa ----------
PRECIO_TARRO = 9000  # valor de cada tarro de pintura

# Usuarios registrados: usuario -> (contraseña, tipo)
USUARIOS = {
    "juan": ("admin", "Administrador"),
    "pepe": ("user", "Usuario"),
}


# ---------- Funciones con la lógica ----------
def obtener_descuento(edad):
    """Devuelve el porcentaje de descuento según la edad."""
    if edad >= 18 and edad <= 30:
        return 0.15
    elif edad > 30:
        return 0.25
    else:
        return 0


def calcular_compra(cantidad, edad):
    """Calcula total sin descuento, monto del descuento y total a pagar."""
    total_sin_descuento = cantidad * PRECIO_TARRO
    descuento = total_sin_descuento * obtener_descuento(edad)
    total_a_pagar = total_sin_descuento - descuento
    return total_sin_descuento, descuento, total_a_pagar


def verificar_usuario(nombre, contrasena):
    """Revisa si el usuario y la contraseña son correctos."""
    if nombre in USUARIOS and USUARIOS[nombre][0] == contrasena:
        tipo = USUARIOS[nombre][1]
        return f"Bienvenido {tipo} {nombre}"
    return "Usuario o contraseña incorrectos"


# ---------- Rutas (páginas) ----------
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None
    error = None
    if request.method == "POST":
        nombre = request.form["nombre"].strip()
        try:
            edad = int(request.form["edad"])
            cantidad = int(request.form["cantidad"])
            if edad < 0 or cantidad < 0:
                error = "La edad y la cantidad no pueden ser negativas."
            else:
                total, descuento, a_pagar = calcular_compra(cantidad, edad)
                resultado = {
                    "nombre": nombre,
                    "total": total,
                    "descuento": descuento,
                    "a_pagar": a_pagar,
                }
        except ValueError:
            error = "Ingresa solo números en edad y cantidad."
    return render_template("ejercicio1.html", resultado=resultado, error=error)


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = None
    if request.method == "POST":
        nombre = request.form["nombre"].strip()
        contrasena = request.form["contrasena"]
        mensaje = verificar_usuario(nombre, contrasena)
    return render_template("ejercicio2.html", mensaje=mensaje)


if __name__ == "__main__":
    app.run(debug=True)
