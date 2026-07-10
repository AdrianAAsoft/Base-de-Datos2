from flask import Blueprint, request, jsonify
from db import get_connection

usuarios_bp = Blueprint("usuarios", __name__)

@usuarios_bp.route("/usuarios", methods=["GET"])
def get_usuarios():
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT id, nombre, email, rol FROM usuarios")
    data = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(data)

@usuarios_bp.route("/usuarios", methods=["POST"])
def create_usuario():
    body = request.get_json()
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO usuarios (nombre, email, password, rol) VALUES (%s, %s, %s, %s)",
        (body["nombre"], body["email"], body["password"], body.get("rol", "usuario"))
    )
    conn.commit()
    new_id = cur.lastrowid
    cur.close()
    conn.close()
    return jsonify({"id": new_id}), 201

@usuarios_bp.route("/login", methods=["POST"])
def login():
    body = request.get_json()
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute(
        "SELECT id, nombre, email, rol FROM usuarios WHERE email=%s AND password=%s",
        (body["email"], body["password"])
    )
    user = cur.fetchone()
    cur.close()
    conn.close()
    if user:
        return jsonify(user)
    return jsonify({"mensaje": "credenciales invalidas"}), 401
