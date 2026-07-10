from flask import Blueprint, request, jsonify
from db import get_connection

juzgados_bp = Blueprint("juzgados", __name__)

@juzgados_bp.route("/juzgados", methods=["GET"])
def get_juzgados():
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM juzgados")
    data = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(data)

@juzgados_bp.route("/juzgados", methods=["POST"])
def create_juzgado():
    body = request.get_json()
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO juzgados (nombre, direccion, telefono) VALUES (%s, %s, %s)",
        (body["nombre"], body.get("direccion"), body.get("telefono"))
    )
    conn.commit()
    new_id = cur.lastrowid
    cur.close()
    conn.close()
    return jsonify({"id": new_id}), 201
