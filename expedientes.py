from flask import Blueprint, request, jsonify
from db import get_connection

expedientes_bp = Blueprint("expedientes", __name__)

@expedientes_bp.route("/expedientes", methods=["GET"])
def get_expedientes():
    estado = request.args.get("estado")
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    if estado:
        cur.execute("SELECT * FROM expedientes WHERE estado=%s", (estado,))
    else:
        cur.execute("SELECT * FROM expedientes")
    data = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(data)

@expedientes_bp.route("/expedientes", methods=["POST"])
def create_expediente():
    body = request.get_json()
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """INSERT INTO expedientes
        (numero_expediente, descripcion, estado, juzgado_id, aseguradora_id, usuario_id)
        VALUES (%s, %s, %s, %s, %s, %s)""",
        (body["numero_expediente"], body.get("descripcion"), body.get("estado", "pendiente"),
         body.get("juzgado_id"), body.get("aseguradora_id"), body.get("usuario_id"))
    )
    conn.commit()
    new_id = cur.lastrowid
    cur.close()
    conn.close()
    return jsonify({"id": new_id}), 201

@expedientes_bp.route("/expedientes/<int:id>/estado", methods=["PUT"])
def update_estado(id):
    body = request.get_json()
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE expedientes SET estado=%s WHERE id=%s", (body["estado"], id))
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({"mensaje": "estado actualizado"})
