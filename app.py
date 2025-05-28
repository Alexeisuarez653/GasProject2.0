from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import date
from flask import flash
from weasyprint import HTML
from flask import make_response
app = Flask(__name__)
app.secret_key = 'gas01'

# Crear base de datos si no existe
def init_db():
    with sqlite3.connect('DB/gas.db') as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS ventas (
                
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fecha TEXT,
                t10 INTEGER,
                t20 INTEGER,
                t30 INTEGER,
                billetes INTEGER,
                monedas_10_5 INTEGER,
                monedas_1_2 INTEGER,
                total_tanques INTEGER,
                total_kg INTEGER,
                total_cambio INTEGER,
                usuario TEXT,
                total_venta REAL
            )
        ''')
       
        conn.execute('''
                CREATE TABLE precios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fecha TEXT,
                precio_t10 REAL,
                precio_t20 REAL,
                precio_t30 REAL
            )
        ''')

@app.route('/')
def index():
    usuario = request.args.get('usuario', 'desconocido')
    with sqlite3.connect('DB/gas.db') as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT precio_t10, precio_t20, precio_t30 FROM precios ORDER BY id DESC LIMIT 1")
        row = cursor.fetchone()

        precios = {
            'precio_t10': row[0] if row else 0,
            'precio_t20': row[1] if row else 0,
            'precio_t30': row[2] if row else 0,
        }
    return render_template('index.html',usuario=usuario, precios=precios )

@app.route('/guardar', methods=['POST'])
def guardar():
    data = request.form
    usuario = data.get("usuario", "desconocido")
    print("Usuario recibido:", usuario)  
    t10 = int(data.get('t10') or 0)
    t20 = int(data.get('t20') or 0)
    t30 = int(data.get('t30') or 0)
    billetes = int(data.get('billetes') or 0)
    monedas_10_5 = int(data.get('monedas_10_5') or 0)
    monedas_1_2 = int(data.get('monedas_1_2') or 0)


    total_tanques = t10 + t20 + t30
    total_kg = (t10 * 10) + (t20 * 20) + (t30 * 30)
    total_cambio = billetes + monedas_10_5 + monedas_1_2
    precio_t10 = float(data.get('precio_t10') or 0)
    precio_t20 = float(data.get('precio_t20') or 0)
    precio_t30 = float(data.get('precio_t30') or 0)
    total_venta = (t10 * precio_t10) + (t20 * precio_t20) + (t30 * precio_t30)
    # Guardar los precios en la tabla precios
    with sqlite3.connect('DB/gas.db') as conn:
        cursor = conn.cursor()
        cursor.execute('''
        INSERT INTO precios (fecha, precio_t10, precio_t20, precio_t30)
        VALUES (?, ?, ?, ?)
        ''', (str(date.today()), precio_t10, precio_t20, precio_t30))
        conn.commit()
    with sqlite3.connect('DB/gas.db') as conn:
        conn.execute('''
    INSERT INTO ventas (fecha, t10, t20, t30, billetes, monedas_10_5, monedas_1_2,
    total_tanques, total_kg, total_cambio, usuario, total_venta)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
    str(date.today()), t10, t20, t30, billetes, monedas_10_5, monedas_1_2,
    total_tanques, total_kg, total_cambio, usuario, total_venta
))
    flash('✅ Registro guardado correctamente.')
    return redirect('/')
@app.route('/historial')
def historial():
    usuario = request.args.get('usuario')  # viene del formulario GET

    with sqlite3.connect('DB/gas.db') as conn:
        cursor = conn.cursor()
        if usuario is not None and usuario != '':
            cursor.execute('''
    SELECT id,fecha, t10, t20, t30, total_tanques, total_kg, billetes,
           monedas_10_5, monedas_1_2, total_cambio, total_venta, usuario
           FROM ventas WHERE usuario = ? ORDER BY fecha DESC
            ''',[usuario])
        else:          
            cursor.execute('''
    SELECT id,fecha, t10, t20, t30, total_tanques, total_kg, billetes,
           monedas_10_5, monedas_1_2, total_cambio, total_venta, usuario
    FROM ventas ORDER BY fecha DESC
    ''')


        registros = cursor.fetchall()

    return render_template('historial.html', registros=registros, usuario=usuario)

@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    if request.method == 'POST':
        data = request.form
        t10 = int(data.get('t10', 0))
        t20 = int(data.get('t20', 0))
        t30 = int(data.get('t30', 0))
        billetes = int(data.get('billetes', 0))
        monedas_10_5 = int(data.get('monedas_10_5', 0))
        monedas_1_2 = int(data.get('monedas_1_2', 0))

        total_tanques = t10 + t20 + t30
        total_kg = (t10 * 10) + (t20 * 20) + (t30 * 30)
        total_cambio = billetes + monedas_10_5 + monedas_1_2

        # Obtener precios desde la base de datos
        with sqlite3.connect('DB/gas.db') as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT precio_t10, precio_t20, precio_t30 FROM precios ORDER BY id DESC LIMIT 1")
            precios = cursor.fetchone()
            print("DEBUG precios extraídos de DB:", precios)
        # Asignar precios (si hay, sino 0)
        if precios:
            precio_t10, precio_t20, precio_t30 = precios
        else:
            precio_t10 = precio_t20 = precio_t30 = 0

        # Calcular total de la venta
        total_venta = (t10 * precio_t10) + (t20 * precio_t20) + (t30 * precio_t30)
        print("T10:", t10, "T20:", t20, "T30:", t30)
        print("Precios:", precio_t10, precio_t20, precio_t30)
        print("Total venta:", total_venta)

        with sqlite3.connect('DB/gas.db') as conn:
            conn.execute('''
                UPDATE ventas SET 
                    t10 = ?, t20 = ?, t30 = ?,
                    billetes = ?, monedas_10_5 = ?, monedas_1_2 = ?,
                    total_tanques = ?, total_kg = ?, total_cambio = ?, total_venta = ?
                WHERE id = ?
            ''', (t10, t20, t30, billetes, monedas_10_5, monedas_1_2,
                  total_tanques, total_kg, total_cambio, total_venta, id))

        flash('✅ Registro actualizado correctamente.')
        return redirect('/historial')

    # Método GET: mostrar formulario
    with sqlite3.connect('DB/gas.db') as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM ventas WHERE id = ?', (id,))
        registro = cursor.fetchone()

    return render_template('editar.html', registro=registro)
@app.route('/eliminar/<int:id>', methods=['POST'])
def eliminar(id): 
    with sqlite3.connect('DB/gas.db') as conn:
        cursor = conn.cursor()
        cursor.execute('DELETE FROM ventas WHERE id = ?', (id,))
        cursor.execute('DELETE FROM precios WHERE id = ?', (id,))
        conn.commit()
        flash('🗑️ Registro eliminado correctamente.')
    return redirect('/historial')

@app.route('/historial/pdf')
def historial_pdf():
    with sqlite3.connect('DB/gas.db') as conn:
        cursor = conn.cursor()
        cursor.execute('''
            SELECT fecha, t10, t20, t30, total_tanques, total_kg,
                   billetes, monedas_10_5, monedas_1_2, total_cambio, usuario, total_venta
            FROM ventas ORDER BY fecha DESC
        ''')
        registros = cursor.fetchall()

    rendered = render_template('pdf_template.html', registros=registros)
    pdf = HTML(string=rendered).write_pdf()

    response = make_response(pdf)
    response.headers['Content-Type'] = 'application/pdf'
    response.headers['Content-Disposition'] = 'inline; filename=historial_ventas.pdf'
    return response

    
#http://127.0.0.1:5000/  <- ruta de navegador para que no se me olvide
if __name__ == '__main__':
    init_db()
    # app.run(host="127.0.0.1", port=5000, debug=True, use_reloader=False)
    app.run()


