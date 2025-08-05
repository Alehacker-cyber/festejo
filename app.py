from flask import Flask, request, render_template_string

app = Flask(__name__)

html = '''
<!DOCTYPE html>
<html>
<head>
    <title>¿Quieres casarte conmigo?</title>
    <style>
        body { font-family: Arial; text-align: center; margin-top: 50px; }
        .mensaje { margin-top: 20px; font-size: 20px; color: #e91e63; }
    </style>
</head>
<body>
    <h1>¿Quieres casarte conmigo?</h1>
    <form method="post">
        <input type="radio" name="respuesta" value="si"> Sí<br><br>
        <input type="radio" name="respuesta" value="no"> No<br><br>
        <input type="submit" value="Enviar">
    </form>
    {% if mensaje %}
        <div class="mensaje">{{ mensaje|safe }}</div>
    {% endif %}
</body>
</html>
'''

@app.route("/", methods=["GET", "POST"])
def index():
    mensaje = ""
    if request.method == "POST":
        respuesta = request.form.get("respuesta")
        if respuesta == "si":
            mensaje = "💖 ¡Lo sabía! 😉"
        elif respuesta == "no":
            mensaje = "😢 Yo pensé que sí me querías..."
    return render_template_string(html, mensaje=mensaje)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)