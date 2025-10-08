// auth.service.ts

import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { BehaviorSubject, Observable } from 'rxjs';
import { environment } from '../../../../environnement';
import { UserEntity } from '../models/user-entity';
import { ApiResponse } from '../../neural-networks/models/api-response-entity';
import { Token } from '../models/token';
import { Router } from '@angular/router';

@Injectable({
  providedIn: 'root'
})
export class AuthService {

  private apiUrl = environment.API_PATH;

  public isLoggedInSubject: BehaviorSubject<boolean>;
  public isLoggedIn: Observable<boolean>;

  constructor(
    private http: HttpClient,
    private router: Router,
  ) {
    this.isLoggedInSubject = new BehaviorSubject<boolean>(!!localStorage.getItem('access_token'));
    this.isLoggedIn = this.isLoggedInSubject.asObservable();
  }

  register(userData: UserEntity): Observable<ApiResponse<Token>> {
    return this.http.post<ApiResponse<Token>>(`${this.apiUrl}/auth/register`, userData);
  }

  login(credentials: UserEntity): Observable<ApiResponse<Token>> {
    return this.http.post<ApiResponse<Token>>(`${this.apiUrl}/auth/login`, credentials);
  }

  refreshToken(refreshToken : string): Observable<ApiResponse<Token>> {
    return this.http.get<ApiResponse<Token>>(`${this.apiUrl}/auth/refresh`, {
      headers: {
        'Authorization': `Bearer ${refreshToken}`
      }
    });
  }

  logout() {
    localStorage.removeItem("access_token");
    localStorage.removeItem("refresh_token");
    this.isLoggedInSubject.next(false);
    this.router.navigate(['/users/login']);
  }


  saveCredentails(token: Token){
    if(token.accessToken){
      localStorage.setItem("access_token", token.accessToken);
    }
    if(token.refreshToken){
      localStorage.setItem("refresh_token", token.refreshToken);
    }
  }
}
