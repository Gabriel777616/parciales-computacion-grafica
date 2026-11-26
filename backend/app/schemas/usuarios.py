from datetime import datetime

from pydantic import BaseModel


class UsuarioCreate(BaseModel):
    identificacion: str
    nombre: str
    apellido: str
    email: str
    cargo: str
    telefono: str
    nombre_usuario: str
    contrasena: str


class UsuarioUpdate(BaseModel):
    identificacion: str
    nombre: str
    apellido: str
    email: str
    cargo: str
    telefono: str
    nombre_usuario: str


class UsuarioEstadoUpdate(BaseModel):
    estado: str


class UsuarioResponse(BaseModel):
    id_usuario: int
    identificacion: str
    nombre: str
    apellido: str
    email: str
    cargo: str
    telefono: str
    nombre_usuario: str
    estado: str
    fecha_creacion: datetime