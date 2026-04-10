from flask import Flask, request, redirect

app = Flask(__name__)

# Lista en memoria
elementos = []

@app.route("/")
def index():
    html = "<h1>Lista de elementos</h1>"
    html += "<ul>"
    
    # Corregimos la sangría aquí:
    for i, elemento in enumerate(elementos):
        html += f"<li>{elemento} <a href='/delete/{i}'>[Borrar]</a></li>"
    
    html += "</ul>"
    
    html += """
    <form method="POST" action="/add">
        <input type="text" name="nuevo_elemento">
        <input type="submit" value="Agregar">
    </form>
    """
    
    return html

@app.route("/add", methods=["POST"])
def add():
    nuevo = request.form.get("nuevo_elemento")
    if nuevo and nuevo.strip() != "":
        elementos.append(nuevo)
    return redirect("/")

@app.route("/delete/<int:indice>")
def delete(indice):
    # Verificamos que el índice sea válido
    if 0 <= indice < len(elementos):
        elementos.pop(indice)
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
