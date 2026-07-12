from flask import Flask, render_template, request

# Se crea la aplicación Flask.
app = Flask(__name__)


# Función para calcular el promedio de tres notas.
def calcular_promedio(nota1, nota2, nota3):
    return (nota1 + nota2 + nota3) / 3


# Función para determinar si el estudiante aprueba o reprueba.
def determinar_estado(promedio, asistencia):
    if promedio >= 40 and asistencia >= 75:
        return "Aprobado"

    return "Reprobado"


# Función para encontrar el nombre con mayor cantidad de caracteres.
def obtener_nombre_mas_largo(nombres):
    return max(nombres, key=len)


# Ruta de la página principal.
@app.route("/")
def inicio():
    return render_template("index.html")


# Ruta correspondiente al ejercicio 1.
# GET muestra el formulario.
# POST procesa los datos enviados.
@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None
    error = None

    if request.method == "POST":
        try:
            # Se obtienen los datos enviados por el formulario.
            nota1 = float(request.form["nota1"])
            nota2 = float(request.form["nota2"])
            nota3 = float(request.form["nota3"])
            asistencia = float(request.form["asistencia"])

            # Validación del rango permitido para las notas.
            notas_validas = all(
                10 <= nota <= 70
                for nota in [nota1, nota2, nota3]
            )

            # Validación del porcentaje de asistencia.
            asistencia_valida = 0 <= asistencia <= 100

            if not notas_validas:
                error = "Las notas deben estar entre 10 y 70."

            elif not asistencia_valida:
                error = "La asistencia debe estar entre 0 y 100."

            else:
                promedio = calcular_promedio(nota1, nota2, nota3)
                estado = determinar_estado(promedio, asistencia)

                resultado = {
                    "promedio": round(promedio, 1),
                    "asistencia": round(asistencia, 1),
                    "estado": estado
                }

        except (ValueError, KeyError):
            error = "Debes ingresar valores numéricos válidos."

    return render_template(
        "ejercicio1.html",
        resultado=resultado,
        error=error
    )


# Ruta correspondiente al ejercicio 2.
@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    resultado = None
    error = None

    if request.method == "POST":
        # strip elimina espacios al comienzo y al final.
        nombre1 = request.form.get("nombre1", "").strip()
        nombre2 = request.form.get("nombre2", "").strip()
        nombre3 = request.form.get("nombre3", "").strip()

        nombres = [nombre1, nombre2, nombre3]

        # Comprueba que ningún nombre esté vacío.
        if not all(nombres):
            error = "Debes completar los tres nombres."

        # Comprueba que sean nombres diferentes.
        elif len({nombre.lower() for nombre in nombres}) != 3:
            error = "Los tres nombres deben ser diferentes."

        # Comprueba que solo contengan letras y espacios.
        elif not all(
            nombre.replace(" ", "").isalpha()
            for nombre in nombres
        ):
            error = "Los nombres solo deben contener letras y espacios."

        else:
            nombre_mas_largo = obtener_nombre_mas_largo(nombres)

            resultado = {
                "nombre": nombre_mas_largo,
                "cantidad": len(nombre_mas_largo)
            }

    return render_template(
        "ejercicio2.html",
        resultado=resultado,
        error=error
    )


# Inicia el servidor solamente cuando se ejecuta este archivo.
if __name__ == "__main__":
    app.run(debug=True)

