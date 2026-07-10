CREATE DATABASE IF NOT EXISTS expedientes_db;
USE expedientes_db;

CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    rol VARCHAR(50) DEFAULT 'usuario',
    fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE juzgados (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(150) NOT NULL,
    direccion VARCHAR(200),
    telefono VARCHAR(30)
);

CREATE TABLE aseguradoras (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(150) NOT NULL,
    contacto VARCHAR(100),
    telefono VARCHAR(30)
);

CREATE TABLE expedientes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    numero_expediente VARCHAR(50) NOT NULL UNIQUE,
    descripcion VARCHAR(255),
    estado ENUM('pendiente', 'en_curso', 'cerrado') DEFAULT 'pendiente',
    juzgado_id INT,
    aseguradora_id INT,
    usuario_id INT,
    fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (juzgado_id) REFERENCES juzgados(id),
    FOREIGN KEY (aseguradora_id) REFERENCES aseguradoras(id),
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
);

CREATE TABLE reportes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    expediente_id INT,
    titulo VARCHAR(150),
    contenido TEXT,
    usuario_id INT,
    fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (expediente_id) REFERENCES expedientes(id),
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
);

INSERT INTO usuarios (nombre, email, password, rol) VALUES
('Admin', 'admin@test.com', 'admin123', 'admin');

INSERT INTO juzgados (nombre, direccion, telefono) VALUES
('Juzgado Primero Civil', 'Calle 1', '555-0001'),
('Juzgado Segundo Penal', 'Calle 2', '555-0002');

INSERT INTO aseguradoras (nombre, contacto, telefono) VALUES
('Aseguradora ABC', 'Juan Perez', '555-1001'),
('Aseguradora XYZ', 'Maria Lopez', '555-1002');
