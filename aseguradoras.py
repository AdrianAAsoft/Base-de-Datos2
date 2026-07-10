from flask import Blueprint, request, jsonify
from db import get_connection

aseguradoras_bp = Blueprint("aseguradoras", __name__)

@aseguradoras_bp.route("/aseguradoras", methods=["GET"])
def get_aseguradoras():
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM aseguradoras")
    data = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(data)

@aseguradoras_bp.route("/aseguradoras", methods=["POST"])
def create_aseguradora():
    body = request.get_json()
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO aseguradoras (nombre, contacto, telefono) VALUES (%s, %s, %s)",
        (body["nombre"], body.get("contacto"), body.get("telefono"))
    )
    conn.commit()
    new_id = cur.lastrowid
    cur.close()
    conn.close()
    return jsonify({"id": new_id}), 201
