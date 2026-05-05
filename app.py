from flask import Flask, request, redirect, render_template, url_for, flash
import sqlite3

app = Flask(__name__)
app.secret_key = 'Unaclavesecreta'

# Función para conectar a la base de datos
def get_db_connection():
    conn = sqlite3.connect("bd_instituto.db")
    conn.row_factory = sqlite3.Row
    return conn



@app.route("/")
def index():
    return redirect(('estudiantes'))

@app.route("/estudiantes")
def estudiantes():
    conn = get_db_connection()
    estudiantes = conn.execute('SELECT * FROM estudiantes').fetchall()
    conn.close()
    return render_template('estudiantes.html',estudiantes=estudiantes)

@app.route("/cursos")
def cursos():
    conn = get_db_connection()
    cursos = conn.execute('SELECT * FROM cursos').fetchall()
    conn.close()
    return render_template('cursos.html',cursos=cursos)

@app.route("/nuevo/curso", methods=['GET','POST'])
def nuevo_curso():
    if request.method == 'POST':
        #leer contrnido del formulario
        descripcion = request.form['descripcion']
        horas = get_db_connection()
        conn.execute("INSERT INTO cursos (descripcion, horas) VALUES(?,?)"),(descripcion,horas)
        
        conn.commit()
        conn.close()
        Flask('Curso agregafo correctamente','success')
        return redirect(url_for('cursos'))
    return render_template('form_curso.html')


@app.route("curso/editar/<int:id>,methods=['GET','POST']")
def editar_curso(id):
    conn = get_db_connection()
    curso = conn.execute("SELECT FROM cursos WHERE id = ?", (id,)).fetchone()
    print(curso.descripcion)
    return render_template('form_curso.htm',curso = curso)


@app.route("/inscripciones")
def inscripciones():
    conn = get_db_connection()
    inscripciones = conn.execute(
        """
      SELECT i.id,
        i.fecha,
        e.nombre ||' '|| e.apellidos as estudiante,
        c.descripcion as curso
        FROM inscripciones i
        JOIN estudiantes e ON i.estudiante_id = e.id
        JOIN cursos c ON i.curso_id = c.id 
        """
        ).fetchall()
        
    conn.close()
    return render_template('inscripciones.html', inscripciones = inscripciones)
        

if __name__ == "__main__":
    app.run(debug=True) 