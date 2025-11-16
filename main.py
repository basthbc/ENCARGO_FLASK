from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio1')
def ejercicio1():
    return render_template('ejercicio1.html')

@app.route('/resultado1', methods=['POST'])
def resultado1():
    n1 = float(request.form['nota1'])
    n2 = float(request.form['nota2'])
    n3 = float(request.form['nota3'])
    asistencia = float(request.form['asistencia'])
    promedio = (n1 + n2 + n3) / 3
    estado = "Aprobado" if promedio >= 40 and asistencia >= 75 else "Reprobado"
    return render_template('ejercicio1_resultado.html', promedio=promedio, estado=estado)

@app.route('/ejercicio2')
def ejercicio2():
    return render_template('ejercicio2.html')

@app.route('/resultado2', methods=['POST'])
def resultado2():
    n1 = request.form['nombre1']
    n2 = request.form['nombre2']
    n3 = request.form['nombre3']
    mayor = max([n1, n2, n3], key=len)
    largo = len(mayor)
    return render_template('ejercicio2_resultado.html', mayor=mayor, largo=largo)

if __name__ == '__main__':
    app.run(debug=True)
