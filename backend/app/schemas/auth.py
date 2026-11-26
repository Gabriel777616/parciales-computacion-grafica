from pydantic import BaseModel


class LoginRequest(BaseModel):
    identificacion: str
    contrasena: str


class LoginResponse(BaseModel):
    id_usuario: int
    identificacion: str
    nombre: str
    apellido: str
    email: str
    cargo: str
    telefono: str
    nombre_usuario: str
    estado: str
