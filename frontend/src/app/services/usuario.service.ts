import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

import { environment } from '../../environments/environment';

import {
  Usuario,
  UsuarioCreateRequest,
  UsuarioUpdateRequest,
  UsuarioEstadoRequest,
  EstadoUsuario
} from '../models/usuario.model';

@Injectable({
  providedIn: 'root'
})
export class UsuarioService {

  private readonly http = inject(HttpClient);

  private readonly apiUrl = `${environment.apiUrl}/usuarios`;

  listar(): Observable<Usuario[]> {
    return this.http.get<Usuario[]>(this.apiUrl);
  }

  obtenerPorId(id: number): Observable<Usuario> {
    return this.http.get<Usuario>(`${this.apiUrl}/${id}`);
  }

  crear(payload: UsuarioCreateRequest): Observable<any> {
    return this.http.post(this.apiUrl, payload);
  }

  actualizar(id: number, payload: UsuarioUpdateRequest): Observable<any> {
    return this.http.put(`${this.apiUrl}/${id}`, payload);
  }

  cambiarEstado(id: number, estado: EstadoUsuario): Observable<any> {

    const payload: UsuarioEstadoRequest = {
      estado
    };

    return this.http.patch(
      `${this.apiUrl}/${id}/estado`,
      payload
    );
  }

}