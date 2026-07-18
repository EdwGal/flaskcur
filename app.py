from flask import Flask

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

@app.route('/saludo/<nombre>')
def saludo(nombre):
    return f"""<h1 style="font-size: 64px; font-family: Arial, sans-serif;">PROBANDO EL EJEMPLO {nombre.upper()} </h1>"""