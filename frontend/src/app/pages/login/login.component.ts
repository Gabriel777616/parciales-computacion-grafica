import { Component, inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';

import { AuthService } from '../../services/auth.service';
import { LoginRequest, UsuarioAuthResponse } from '../../models/auth.model';

@Component({
  selector: 'app-login',
  standalone: true,
  imports: [
    CommonModule,
    FormsModule
  ],
  templateUrl: './login.component.html',
  styleUrl: './login.component.scss'
})
export class LoginComponent {

  private readonly authService = inject(AuthService);
  private readonly router = inject(Router);

  identificacion = '';
  contrasena = '';

  cargando = false;
  error = '';
  usuario: UsuarioAuthResponse | null = null;

  iniciarSesion(): void {

    this.error = '';
    this.usuario = null;
    this.cargando = true;

    const payload: LoginRequest = {
      identificacion: this.identificacion,
      contrasena: this.contrasena
    };

    this.authService.login(payload).subscribe({
      next: (response) => {
        this.usuario = response;
        this.cargando = false;
        this.router.navigate(['/usuarios']);
      },
      error: (error) => {
        this.cargando = false;

        const mensaje =
          error?.error?.detail ??
          'Error al iniciar sesion';

        this.error = mensaje;
      }
    });
  }

}