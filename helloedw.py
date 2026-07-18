from flask import Flask
app = Flask(__name__)
@app.route('/hello')
def hello():
    return """<h1 style="font-size: 64px; font-family: Arial, sans-serif;">HELLO EDWARD </h1>"""

if __name__ == '__main__':
    app.run(debug=True)
