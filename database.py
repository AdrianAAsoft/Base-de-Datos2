import os
import time
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import sessionmaker, declarative_base

# Configuración de conexión a MariaDB (contenedor Docker).
# Los valores por defecto coinciden con el docker-compose.yml del proyecto,
# pero pueden sobreescribirse con variables de entorno (.env).
DB_USER = os.getenv("DB_USER", "app_user")
DB_PASSWORD = os.getenv("DB_PASSWORD", "app_password")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_NAME = os.getenv("DB_NAME", "inventario_db")

SQLALCHEMY_DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(SQLALCHEMY_DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


class Producto(Base):
    """
    Caso de uso: Sistema de Inventario de una tienda.
    Cada producto tiene un id, nombre, descripción, precio y stock disponible.
    """
    __tablename__ = "productos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    descripcion = Column(String(255), nullable=True)
    precio = Column(Float, nullable=False)
    stock = Column(Integer, nullable=False, default=0)


def crear_tablas(intentos: int = 10, espera_segundos: int = 3):
    """
    Crea las tablas si no existen.
    """
    for intento in range(1, intentos + 1):
        try:
            Base.metadata.create_all(bind=engine)
            print("Conexión a MariaDB exitosa. Tablas verificadas/creadas.")
            return
        except OperationalError as e:
            print(f"[{intento}/{intentos}] MariaDB no disponible aún, reintentando en {espera_segundos}s...")
            time.sleep(espera_segundos)
    raise RuntimeError("No se pudo conectar a MariaDB después de varios intentos.")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
