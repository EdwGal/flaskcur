from flask import Flask, redirect, url_for, request, render_template

app = Flask(__name__)

@app.route('/')
def index():
    #return """<h1 style="font-size: 64px; font-family: Arial, sans-serif;">HELLO EDWARD </h1>"""
    return render_template("index.html", titulo="Bienvenido a mi sitio web", mensaje="Este es un mensaje de bienvenida.")

@app.route('/contacto')
def contacto():
    return """<h1 style="font-size: 64px; font-family: Arial, sans-serif;">CONTACTO</h1>""" 

@app.route('/nosotros')
def nosotros():
    return """<h1 style="font-size: 64px; font-family: Arial, sans-serif;">NOSOdadqwdqwdqTROS</h1>"""

@app.route("/saludo/")
def saludo():
    return """<h1 style="font-size: 64px; font-family: Arial, sans-serif;">holaO</h1>"""

@app.route('/saludon/<nombre>/<int:sueldo>/')    
@app.route('/saludon/<nombre>')
@app.route('/saludon/')
def saludon(nombre=None, sueldo=None):
    print(nombre)
    if nombre is not None:
        if sueldo is not None:
            return f"""<h1 style="font-size: 64px; font-family: Arial, sans-serif;">hola {nombre} tu sueldo es {sueldo*2}</h1>"""
        return f"""<h1 style="font-size: 64px; font-family: Arial, sans-serif;">hola {nombre}</h1>"""
    else:
        return f"""<h1 style="font-size: 64px; font-family: Arial, sans-serif;">hola desconocido </h1>"""
    
@app.route('/login/<name>/')
@app.route('/login/')
def login(name=None):
    print(name)
    if name is not None:
        #return redirect(f"/dashboard/{name}")
        return redirect(url_for("dashboard", name=name))
    else:
        return f"""<h1 style="font-size: 64px; font-family: Arial, sans-serif;">Por favor ngresa tu nombre </h1>"""

@app.route("/dashboard/<name>/")
@app.route("/dashboard/")
def dashboard(name=None):
    if name is not None:
        return f"""<h1 style="font-size: 64px; font-family: Arial, sans-serif;">BIENVEIDO AL DASHBORD {name}</h1>"""
    return redirect(url_for("login"))
    #return redirect("https://google.com")
#vamos atrabajar con formulario de login

@app.route('/logearse/', methods=['GET', 'POST'])
def logearse():
    #print(request.method)
    if request.method == 'POST':
        # Aquí puedes agregar la lógica para verificar el usuario y la contraseña
        username = request.form['username']
        password = request.form['password']
        #print(f"Usuario: {username}, Contraseña: {password}")
        if username and password:  # Verifica que ambos campos no estén vacíos
            return redirect(url_for("profile", name=username))
    return """
    <form method="POST" style="background-color: #f2f2f2; padding: 20px; border-radius: 5px; width: 300px; margin: auto;">
        <h3>ingresa tus datos para iniciar sesión</h3>
        <label for="name">Usuario:</label>
        <input type="text" id="name" name="username"> <br><br>
        <label for="password">Contraseña:</label>
        <input type="password" id="password" name="password"> <br><br>
        <input type="submit" value="Iniciar sesión">
    </form>
"""
@app.route("/profile/<name>/")
@app.route("/profile/")
def profile(name=None):
    if name is not None:
        return f"""<h1 style="font-size: 64px; font-family: Arial, sans-serif;">BIENVEIDO AL DASHBORD {name}</h1>"""
    return redirect(url_for("logearse"))