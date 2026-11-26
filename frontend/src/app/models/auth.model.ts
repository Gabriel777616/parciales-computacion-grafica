export interface LoginRequest {
  identificacion: string;
  contrasena: string;
}

export interface UsuarioAuthResponse {
  id_usuario: number;
  identificacion: string;
  nombre: string;
  apellido: string;
  email: string;
  cargo: string;
  telefono: string;
  nombre_usuario: string;
  estado: string;
}