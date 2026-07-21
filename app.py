from flask import Flask, redirect, url_for

app = Flask(__name__)

@app.route('/')
def index():
    return """<h1 style="font-size: 64px; font-family: Arial, sans-serif;">HELLO EDWARD </h1>"""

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
        return redirect(f"/dashboard/{name}")
    else:
        return f"""<h1 style="font-size: 64px; font-family: Arial, sans-serif;">Por favor ngresa tu nombre </h1>"""

@app.route("/dashboard/<name>/")
@app.route("/dashboard/")
def dashboard(name=None):
    if name is not None:
        return f"""<h1 style="font-size: 64px; font-family: Arial, sans-serif;">BIENVEIDO AL DASHBORD {name}</h1>"""
    return redirect("/login/")
    #return redirect("https://google.com")
@app.route("/ejemplo")
def example():
    print(url_for("dashboard", name="Edward"))
    return "ejemplo"
