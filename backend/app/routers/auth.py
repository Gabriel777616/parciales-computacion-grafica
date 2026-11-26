from fastapi import APIRouter, HTTPException
from app.database import get_connection
from app.schemas.auth import LoginRequest, LoginResponse

router = APIRouter()


@router.post("/login", response_model=LoginResponse)
def login(data: LoginRequest):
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
                    contrasena,
                    estado
                FROM usuarios
                WHERE identificacion = %s
                """,
                (data.identificacion,),
            )
            usuario = cursor.fetchone()

        if usuario is None:
            raise HTTPException(status_code=401, detail="Usuario no existe")

        if usuario["contrasena"] != data.contrasena:
            raise HTTPException(status_code=401, detail="Contrasena incorrecta")

        if usuario["estado"] != "Activado":
            raise HTTPException(status_code=401, detail="Usuario desactivado")

        return {
            "id_usuario": usuario["id_usuario"],
            "identificacion": usuario["identificacion"],
            "nombre": usuario["nombre"],
            "apellido": usuario["apellido"],
            "email": usuario["email"],
            "cargo": usuario["cargo"],
            "telefono": usuario["telefono"],
            "nombre_usuario": usuario["nombre_usuario"],
            "estado": usuario["estado"],
        }
    finally:
        connection.close()
