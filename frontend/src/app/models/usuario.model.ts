export type CargoUsuario =
  | 'Doctor'
  | 'Especialista'
  | 'Administrativo';

export type EstadoUsuario =
  | 'Activado'
  | 'Desactivado';

export interface Usuario {
  id_usuario: number;
  identificacion: string;
  nombre: string;
  apellido: string;
  email: string;
  cargo: CargoUsuario;
  telefono: string;
  nombre_usuario: string;
  estado: EstadoUsuario;
  fecha_creacion: string;
}

export interface UsuarioCreateRequest {
  identificacion: string;
  nombre: string;
  apellido: string;
  email: string;
  cargo: CargoUsuario;
  telefono: string;
  nombre_usuario: string;
  contrasena: string;
}

export interface UsuarioUpdateRequest {
  identificacion: string;
  nombre: string;
  apellido: string;
  email: string;
  cargo: CargoUsuario;
  telefono: string;
  nombre_usuario: string;
}

export interface UsuarioEstadoRequest {
  estado: EstadoUsuario;
}