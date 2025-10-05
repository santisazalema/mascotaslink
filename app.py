from flask import Flask, request, render_template, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)

# Asegura la carpeta 'instance'
os.makedirs(app.instance_path, exist_ok=True)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(app.instance_path, 'mascotaslink.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100))
    email = db.Column(db.String(100), unique=True)
    telefono = db.Column(db.String(20))
    mascotas = db.relationship('Mascota', backref='dueño', lazy=True)

class Mascota(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100))
    especie = db.Column(db.String(50))
    raza = db.Column(db.String(50))
    edad = db.Column(db.Integer)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id'))

class Cita(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    mascota_id = db.Column(db.Integer, db.ForeignKey('mascota.id'))
    servicio = db.Column(db.String(100))
    fecha = db.Column(db.Date)
    hora = db.Column(db.Time)
    estado = db.Column(db.String(20), default='pendiente')

@app.route('/')
def index():
    citas = Cita.query.all()
    return render_template('index.html', citas=citas)

@app.route('/nuevo_usuario', methods=['GET', 'POST'])
def nuevo_usuario():
    error = None
    if request.method == 'POST':
        nombre = request.form['nombre']
        email = request.form['email']
        telefono = request.form['telefono']
        if Usuario.query.filter_by(email=email).first():
            error = 'El correo ya está registrado. Usa uno diferente.'
        else:
            usuario = Usuario(nombre=nombre, email=email, telefono=telefono)
            db.session.add(usuario)
            db.session.commit()
            return redirect(url_for('ver_usuarios'))
    return render_template('nuevo_usuario.html', error=error)

@app.route('/nueva_mascota/<int:usuario_id>', methods=['GET', 'POST'])
def nueva_mascota(usuario_id):
    error = None
    if request.method == 'POST':
        nombre = request.form['nombre']
        especie = request.form['especie']
        raza = request.form['raza']
        edad = int(request.form['edad'])
        if not Usuario.query.get(usuario_id):
            error = 'No existe un usuario con ese ID.'
        else:
            mascota = Mascota(nombre=nombre, especie=especie, raza=raza, edad=edad, usuario_id=usuario_id)
            db.session.add(mascota)
            db.session.commit()
            return redirect(url_for('ver_mascotas'))
    return render_template('nueva_mascota.html', usuario_id=usuario_id, error=error)

@app.route('/nueva_cita', methods=['GET', 'POST'])
def nueva_cita():
    error = None
    mascotas = Mascota.query.all()
    if not mascotas:
        error = "Primero debes registrar al menos una mascota."
    if request.method == 'POST':
        mascota_id = int(request.form['mascota_id'])
        servicio = request.form['servicio']
        fecha = datetime.strptime(request.form['fecha'], '%Y-%m-%d').date()
        hora = datetime.strptime(request.form['hora'], '%H:%M').time()
        if not Mascota.query.get(mascota_id):
            error = 'La mascota no existe.'
        else:
            cita = Cita(mascota_id=mascota_id, servicio=servicio, fecha=fecha, hora=hora)
            db.session.add(cita)
            db.session.commit()
            return redirect(url_for('index'))
    return render_template('nueva_cita.html', mascotas=mascotas, error=error)

@app.route('/ver_usuarios')
def ver_usuarios():
    usuarios = Usuario.query.all()
    return render_template('ver_usuarios.html', usuarios=usuarios)

@app.route('/ver_mascotas')
def ver_mascotas():
    mascotas = Mascota.query.all()
    return render_template('ver_mascotas.html', mascotas=mascotas)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', port=port, debug=True)
