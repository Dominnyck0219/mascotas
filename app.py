from flask import Flask, render_template, redirect, url_for, request, session

app = Flask(__name__)
app.secret_key = "clave-secreta-dominnyck"  # Necesaria para manejar sesiones

# =========================
# Datos de ejemplo (productos)
# =========================
productos = [
    {"id": 1, "nombre": "Tapetes Petys", "precio": 25000, "imagen": "producto1.jpg"},
    {"id": 2, "nombre": "Nutre Can", "precio": 80000, "imagen": "producto2.jpg"},
    {"id": 3, "nombre": "Juguete Interactivo", "precio": 15000, "imagen": "producto3.jpg"},
]

# =========================
# Rutas principales
# =========================
@app.route("/")
def home():
    return render_template("home.html")

@app.route("/productos")
def ver_productos():
    return render_template("productos.html", productos=productos)

@app.route("/carrito")
def ver_carrito():
    carrito = session.get("carrito", [])
    total = sum(item["precio"] for item in carrito)
    return render_template("carrito.html", carrito=carrito, total=total)

@app.route("/quienes-somos")
def quienes_somos():
    return render_template("quienes-somos.html")

@app.route("/contacto", methods=["GET", "POST"])
def contacto():
    if request.method == "POST":
        nombre = request.form["nombre"]
        email = request.form["email"]
        mensaje = request.form["mensaje"]
        # Aquí podrías guardar en BD o enviar un correo
        print(f"Nuevo mensaje de {nombre} ({email}): {mensaje}")
        return redirect(url_for("home"))
    return render_template("contacto.html")

# =========================
# Funciones del carrito
# =========================
@app.route("/agregar/<int:producto_id>")
def agregar_carrito(producto_id):
    if "carrito" not in session:
        session["carrito"] = []

    producto = next((p for p in productos if p["id"] == producto_id), None)
    if producto:
        session["carrito"].append(producto)
        session.modified = True
    return redirect(url_for("ver_carrito"))

@app.route("/vaciar")
def vaciar_carrito():
    session.pop("carrito", None)
    return redirect(url_for("ver_carrito"))

# =========================
# Ejecutar servidor
# =========================
if __name__ == "__main__":
    app.run(debug=True)
