DROP DATABASE IF EXISTS db_GabrielSalazar;

CREATE DATABASE db_GabrielSalazar
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE db_GabrielSalazar;

CREATE TABLE usuarios (
    id_usuario INT AUTO_INCREMENT PRIMARY KEY,

    identificacion VARCHAR(30) NOT NULL UNIQUE,

    nombre VARCHAR(100) NOT NULL,

    apellido VARCHAR(100) NOT NULL,

    email VARCHAR(150) NOT NULL UNIQUE,

    cargo ENUM(
        'Doctor',
        'Especialista',
        'Administrativo'
    ) NOT NULL,

    telefono VARCHAR(20) NOT NULL,

    nombre_usuario VARCHAR(80) NOT NULL UNIQUE,

    contrasena VARCHAR(255) NOT NULL,

    estado ENUM(
        'Activado',
        'Desactivado'
    ) NOT NULL DEFAULT 'Activado',

    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_usuarios_identificacion
ON usuarios(identificacion);

CREATE INDEX idx_usuarios_nombre_usuario
ON usuarios(nombre_usuario);

CREATE INDEX idx_usuarios_email
ON usuarios(email);

CREATE INDEX idx_usuarios_estado
ON usuarios(estado);

INSERT INTO usuarios
(
    identificacion,
    nombre,
    apellido,
    email,
    cargo,
    telefono,
    nombre_usuario,
    contrasena,
    estado
)
VALUES
(
    '10010001',
    'Laura',
    'Martinez',
    'laura.martinez@hospital.com',
    'Doctor',
    '3001111111',
    'lmartinez',
    'Doctor123',
    'Activado'
),
(
    '10010002',
    'Carlos',
    'Gomez',
    'carlos.gomez@hospital.com',
    'Especialista',
    '3002222222',
    'cgomez',
    'Especialista123',
    'Activado'
),
(
    '10010003',
    'Diana',
    'Castro',
    'diana.castro@hospital.com',
    'Administrativo',
    '3003333333',
    'dcastro',
    'Admin123',
    'Desactivado'
),
(
    '10010004',
    'Andres',
    'Ruiz',
    'andres.ruiz@hospital.com',
    'Doctor',
    '3004444444',
    'aruiz',
    'Doctor456',
    'Activado'
),
(
    '10010005',
    'Valentina',
    'Mora',
    'valentina.mora@hospital.com',
    'Especialista',
    '3005555555',
    'vmora',
    'Especialista456',
    'Desactivado'
);
