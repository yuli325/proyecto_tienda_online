from flask import Flask, render_template

app = Flask(__name__)

# Página principal
@app.route('/')
def inicio():
    return render_template('index.html')

# Página de ofertas
@app.route('/ofertas')
def ofertas():
    return render_template('ofertas.html')

# Página de contacto
@app.route('/contacto')
def contacto():
    return render_template('contacto.html')

# Ruta dinámica de producto
@app.route('/producto/<nombre>')
def producto(nombre):
    return f'Producto: {nombre} – disponible.'

if __name__ == '__main__':
    app.run(debug=True)