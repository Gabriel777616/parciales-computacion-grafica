from fastapi import APIRouter
from fastapi import HTTPException

from app.database import get_connection

from app.schemas.usuarios import UsuarioCreate
from app.schemas.usuarios import UsuarioUpdate
from app.schemas.usuarios import UsuarioEstadoUpdate

router = APIRouter()


@router.get("/")
def listar_usuarios():

    connection = get_connection()

    try:

        with connection.cursor() as cursor:

            cursor.execute(
                """
                SELECT
                    id_usuario,
                    identificacion,
                    nombre,
                    apellido,
                    email,
                    cargo,
                    telefono,
                    nombre_usuario,
                    estado,
                    fecha_creacion
                FROM usuarios
                ORDER BY id_usuario
                """
            )

            return cursor.fetchall()

    finally:
        connection.close()


@router.get("/{id_usuario}")
def obtener_usuario(id_usuario: int):

    connection = get_connection()

    try:

        with connection.cursor() as cursor:

            cursor.execute(
                """
                SELECT
                    id_usuario,
                    identificacion,
                    nombre,
                    apellido,
                    email,
                    cargo,
                    telefono,
                    nombre_usuario,
                    estado,
                    fecha_creacion
                FROM usuarios
                WHERE id_usuario = %s
                """,
                (id_usuario,)
            )

            usuario = cursor.fetchone()

            if usuario is None:
                raise HTTPException(
                    status_code=404,
                    detail="Usuario no encontrado"
                )

            return usuario

    finally:
        connection.close()


@router.post("/")
def crear_usuario(data: UsuarioCreate):

    connection = get_connection()

    try:

        with connection.cursor() as cursor:

            cursor.execute(
                """
                SELECT COUNT(*) AS total
                FROM usuarios
                WHERE identificacion=%s
                OR email=%s
                OR nombre_usuario=%s
                """,
                (
                    data.identificacion,
                    data.email,
                    data.nombre_usuario
                )
            )

            existe = cursor.fetchone()

            if existe["total"] > 0:
                raise HTTPException(
                    status_code=409,
                    detail="Identificacion, email o nombre_usuario duplicado"
                )

            cursor.execute(
                """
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
                (%s,%s,%s,%s,%s,%s,%s,%s,'Activado')
                """,
                (
                    data.identificacion,
                    data.nombre,
                    data.apellido,
                    data.email,
                    data.cargo,
                    data.telefono,
                    data.nombre_usuario,
                    data.contrasena
                )
            )

            connection.commit()

            return {
                "message": "Usuario creado correctamente"
            }

    finally:
        connection.close()


@router.put("/{id_usuario}")
def actualizar_usuario(id_usuario: int, data: UsuarioUpdate):

    connection = get_connection()

    try:

        with connection.cursor() as cursor:

            cursor.execute(
                """
                UPDATE usuarios
                SET
                    identificacion=%s,
                    nombre=%s,
                    apellido=%s,
                    email=%s,
                    cargo=%s,
                    telefono=%s,
                    nombre_usuario=%s
                WHERE id_usuario=%s
                """,
                (
                    data.identificacion,
                    data.nombre,
                    data.apellido,
                    data.email,
                    data.cargo,
                    data.telefono,
                    data.nombre_usuario,
                    id_usuario
                )
            )

            connection.commit()

            return {
                "message": "Usuario actualizado"
            }

    finally:
        connection.close()


@router.patch("/{id_usuario}/estado")
def cambiar_estado(id_usuario: int, data: UsuarioEstadoUpdate):

    connection = get_connection()

    try:

        with connection.cursor() as cursor:

            cursor.execute(
                """
                UPDATE usuarios
                SET estado=%s
                WHERE id_usuario=%s
                """,
                (
                    data.estado,
                    id_usuario
                )
            )

            connection.commit()

            return {
                "message": "Estado actualizado"
            }

    finally:
        connection.close()