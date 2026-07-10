# Sistema de Expedientes - API REST

Prototipo de base de datos + API en Flask para gestionar usuarios, juzgados,
aseguradoras y expedientes (pendientes, en curso, cerrados) con reportes asociados.

## Estructura

```
proyecto/
  init.sql            -> script de creación de la base de datos
  app.py              -> arranca Flask y registra los blueprints
  db.py               -> conexión a MySQL
  usuarios.py         -> rutas de usuarios + login
  juzgados.py         -> rutas de juzgados
  aseguradoras.py     -> rutas de aseguradoras
  expedientes.py      -> rutas de expedientes
  reportes.py         -> rutas de reportes
  requirements.txt
  Dockerfile
  docker-compose.yml
```

## Opción 1: Correr todo con Docker (recomendado)

Requiere Docker y Docker Compose instalados.

```bash
docker-compose up --build
```

Esto levanta:
- MySQL en el puerto 3306 (con la base de datos ya creada e inicializada)
- API Flask en http://localhost:5000

Para detener:
```bash
docker-compose down
```

Para borrar también los datos:
```bash
docker-compose down -v
```

## Opción 2: Correr sin Docker

1. Instalar y correr MySQL localmente.
2. Ejecutar el script de la base de datos:
```bash
mysql -u root -p < init.sql
```
3. Instalar dependencias de Python:
```bash
pip install -r requirements.txt
```
4. Configurar variables de entorno (opcional, tienen valores por defecto):
```bash
export DB_HOST=localhost
export DB_USER=root
export DB_PASSWORD=root123
export DB_NAME=expedientes_db
```
5. Correr la API:
```bash
python app.py
```

La API queda disponible en http://localhost:5000

## Endpoints

### Login
- POST /login  -> body: {"email", "password"}

### Usuarios
- GET /usuarios
- POST /usuarios -> body: {"nombre","email","password","rol"}

### Juzgados
- GET /juzgados
- POST /juzgados -> body: {"nombre","direccion","telefono"}

### Aseguradoras
- GET /aseguradoras
- POST /aseguradoras -> body: {"nombre","contacto","telefono"}

### Expedientes
- GET /expedientes            (lista todos)
- GET /expedientes?estado=pendiente|en_curso|cerrado  (filtra por estado)
- POST /expedientes -> body: {"numero_expediente","descripcion","estado","juzgado_id","aseguradora_id","usuario_id"}
- PUT /expedientes/<id>/estado -> body: {"estado"}  (cambia pendiente/en_curso/cerrado)

### Reportes
- GET /reportes
- POST /reportes -> body: {"expediente_id","titulo","contenido","usuario_id"}

## Datos de ejemplo

Al iniciar la base de datos se crea automatico:
- Un usuario admin (admin@test.com / admin123)
- 2 juzgados de ejemplo
- 2 aseguradoras de ejemplo
