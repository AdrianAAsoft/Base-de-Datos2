from flask import Blueprint, request, jsonify
from db import get_connection

reportes_bp = Blueprint("reportes", __name__)

@reportes_bp.route("/reportes", methods=["GET"])
def get_reportes():
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM reportes")
    data = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(data)

@reportes_bp.route("/reportes", methods=["POST"])
def create_reporte():
    body = request.get_json()
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO reportes (expediente_id, titulo, contenido, usuario_id) VALUES (%s, %s, %s, %s)",
        (body.get("expediente_id"), body.get("titulo"), body.get("contenido"), body.get("usuario_id"))
    )
    conn.commit()
    new_id = cur.lastrowid
    cur.close()
    conn.close()
    return jsonify({"id": new_id}), 201
