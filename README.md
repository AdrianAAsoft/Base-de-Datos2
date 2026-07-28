# API CRUD - Sistema de Inventario (FastAPI)

## Caso de uso (Parte II)
Un pequeño **sistema de inventario** para una tienda: se necesita registrar,
consultar, actualizar y eliminar productos (nombre, descripción, precio, stock).
Este es un ejemplo típico donde una API CRUD resuelve el problema: el negocio
necesita mantener su catálogo de productos actualizado desde una app web,
móvil o desde otro sistema, sin acceso directo a la base de datos.

## Estructura del proyecto
```
api_crud/
├── main.py                  # Endpoints (INSERT, SELECT, UPDATE, DELETE)
├── database.py               # Conexión SQLAlchemy + modelo Producto
├── schemas.py                 # Validación de datos con Pydantic
├── requirements.txt
└── Postman_Collection.json    # Colección lista para importar en Postman
```

## Base de datos: MariaDB en Docker
Este proyecto ahora usa **MariaDB** en lugar de SQLite. La conexión se
configura por variables de entorno (ver `.env.example`):

| Variable     | Valor por defecto |
|--------------|--------------------|
| DB_USER      | app_user            |
| DB_PASSWORD  | app_password         |
| DB_HOST      | localhost (o `db` dentro de docker-compose) |
| DB_PORT      | 3306                 |
| DB_NAME      | inventario_db         |

### Opción A: Levantar TODO con docker-compose (MariaDB + API)
```bash
docker compose up --build
```
Esto levanta:
- `db`: contenedor MariaDB 11, con la base `inventario_db` ya creada.
- `api`: contenedor con la API FastAPI, esperando a que MariaDB esté lista
  (healthcheck) antes de arrancar.

La API queda en: http://localhost:8000/docs

### Opción B: Solo MariaDB en Docker, API en local
```bash
docker compose up -d db
pip install -r requirements.txt
uvicorn main:app --reload
```
(usa `DB_HOST=localhost` ya que la API corre fuera de Docker)

### Detener y borrar todo (incluye el volumen de datos)
```bash
docker compose down -v
```

## Parte I - Endpoints CRUD

| Operación | Método | Ruta                  | Descripción                       |
|-----------|--------|------------------------|------------------------------------|
| INSERT    | POST   | /productos              | Crea un producto nuevo             |
| SELECT    | GET    | /productos              | Lista todos los productos          |
| SELECT    | GET    | /productos/{id}          | Consulta un producto por id        |
| UPDATE    | PUT    | /productos/{id}          | Edita un producto existente        |
| DELETE    | DELETE | /productos/{id}          | Elimina un producto                |

### Ejemplo INSERT (POST /productos)
```json
{
  "nombre": "Laptop HP",
  "descripcion": "Laptop 15 pulgadas, 8GB RAM",
  "precio": 549.99,
  "stock": 10
}
```

## Parte II - Conceptos de Postman aplicados
La colección `Postman_Collection.json` incluye:

1. **Variables de entorno/colección**: `{{base_url}}` y `{{producto_id}}`,
   para no repetir la URL en cada request y para reutilizar el id creado.
2. **Encadenamiento de requests**: en el request de INSERT hay un script de
   test que guarda el `id` devuelto en la variable `producto_id`, y los
   siguientes requests (SELECT, UPDATE, DELETE) la reutilizan automáticamente.
3. **Tests automatizados** (pestaña *Tests* de Postman, con `pm.test`):
   se valida el código de estado (201, 200, 404) y el contenido del JSON
   de respuesta en cada operación.
4. **Organización en carpetas/colección**: los 4 requests están agrupados
   en una sola colección siguiendo el orden lógico del CRUD.

### Cómo importar en Postman
1. Abrir Postman → *Import* → seleccionar `Postman_Collection.json`.
2. Verificar que la variable `base_url` apunte a `http://127.0.0.1:8000`
   (o el puerto que uses).
3. Ejecutar en orden: INSERT → SELECT → UPDATE → DELETE (usando el *Runner*
   de Postman se puede correr toda la colección de una vez y ver los tests).
