import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

import { environment } from '../../environments/environment';
import { LoginRequest, UsuarioAuthResponse } from '../models/auth.model';

@Injectable({
  providedIn: 'root'
})
export class AuthService {

  private readonly http = inject(HttpClient);

  private readonly apiUrl = environment.apiUrl;

  login(payload: LoginRequest): Observable<UsuarioAuthResponse> {
    return this.http.post<UsuarioAuthResponse>(
      `${this.apiUrl}/auth/login`,
      payload
    );
  }

}