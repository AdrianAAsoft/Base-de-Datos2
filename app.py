from flask import Flask
from usuarios import usuarios_bp
from juzgados import juzgados_bp
from aseguradoras import aseguradoras_bp
from expedientes import expedientes_bp
from reportes import reportes_bp

app = Flask(__name__)

app.register_blueprint(usuarios_bp)
app.register_blueprint(juzgados_bp)
app.register_blueprint(aseguradoras_bp)
app.register_blueprint(expedientes_bp)
app.register_blueprint(reportes_bp)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
