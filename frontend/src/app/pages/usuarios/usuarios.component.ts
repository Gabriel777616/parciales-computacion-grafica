import { CommonModule } from '@angular/common';
import { Component, inject } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';

import { UsuarioService } from '../../services/usuario.service';
import {
  Usuario,
  UsuarioCreateRequest,
  UsuarioUpdateRequest,
  EstadoUsuario
} from '../../models/usuario.model';

@Component({
  selector: 'app-usuarios',
  standalone: true,
  imports: [
    CommonModule,
    FormsModule
  ],
  templateUrl: './usuarios.component.html',
  styleUrl: './usuarios.component.scss'
})
export class UsuariosComponent {

  private readonly usuarioService = inject(UsuarioService);
  private readonly router = inject(Router);

  usuarios: Usuario[] = [];

  mensaje = '';
  error = '';

  editando = false;
  usuarioSeleccionado: Usuario | null = null;

  formulario: UsuarioCreateRequest = {
    identificacion: '',
    nombre: '',
    apellido: '',
    email: '',
    cargo: 'Doctor',
    telefono: '',
    nombre_usuario: '',
    contrasena: ''
  };

  ngOnInit(): void {
    this.listar();
  }

  listar(): void {
    this.usuarioService.listar().subscribe({
      next: (data) => {
        this.usuarios = data;
      },
      error: () => {
        this.error = 'No fue posible cargar usuarios';
      }
    });
  }

  guardar(): void {

    this.mensaje = '';
    this.error = '';

    if (this.editando && this.usuarioSeleccionado) {

      const payload: UsuarioUpdateRequest = {
        identificacion: this.formulario.identificacion,
        nombre: this.formulario.nombre,
        apellido: this.formulario.apellido,
        email: this.formulario.email,
        cargo: this.formulario.cargo,
        telefono: this.formulario.telefono,
        nombre_usuario: this.formulario.nombre_usuario
      };

      this.usuarioService.actualizar(
        this.usuarioSeleccionado.id_usuario,
        payload
      ).subscribe({
        next: () => {
          this.mensaje = 'Usuario actualizado';
          this.cancelarEdicion();
          this.listar();
        },
        error: () => {
          this.error = 'Error actualizando usuario';
        }
      });

      return;
    }

    this.usuarioService.crear(this.formulario).subscribe({
      next: () => {
        this.mensaje = 'Usuario creado';
        this.limpiarFormulario();
        this.listar();
      },
      error: (e) => {
        this.error = e?.error?.detail ?? 'Error creando usuario';
      }
    });
  }

  editar(usuario: Usuario): void {

    this.editando = true;
    this.usuarioSeleccionado = usuario;

    this.formulario.identificacion = usuario.identificacion;
    this.formulario.nombre = usuario.nombre;
    this.formulario.apellido = usuario.apellido;
    this.formulario.email = usuario.email;
    this.formulario.cargo = usuario.cargo;
    this.formulario.telefono = usuario.telefono;
    this.formulario.nombre_usuario = usuario.nombre_usuario;
    this.formulario.contrasena = '';
  }

  cambiarEstado(usuario: Usuario): void {

    const nuevoEstado: EstadoUsuario =
      usuario.estado === 'Activado'
        ? 'Desactivado'
        : 'Activado';

    this.usuarioService.cambiarEstado(
      usuario.id_usuario,
      nuevoEstado
    ).subscribe({
      next: () => {
        this.listar();
      }
    });
  }

  cancelarEdicion(): void {
    this.editando = false;
    this.usuarioSeleccionado = null;
    this.limpiarFormulario();
  }

  limpiarFormulario(): void {
    this.formulario = {
      identificacion: '',
      nombre: '',
      apellido: '',
      email: '',
      cargo: 'Doctor',
      telefono: '',
      nombre_usuario: '',
      contrasena: ''
    };
  }

  volverLogin(): void {
    this.router.navigate(['']);
  }

}