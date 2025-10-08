import { Injectable } from '@angular/core';
import { HttpInterceptor, HttpRequest, HttpHandler, HttpEvent, HttpErrorResponse } from '@angular/common/http';
import { Observable, throwError } from 'rxjs';
import { catchError, switchMap } from 'rxjs/operators';
import { AuthService } from '../users/services/auth.service';

@Injectable()
export class ApiKeyInterceptor implements HttpInterceptor {

  constructor(private authService: AuthService) {}

  intercept(req: HttpRequest<any>, next: HttpHandler): Observable<HttpEvent<any>> {
    if (req.url.includes('/api/v1/auth/refresh')) {
      return next.handle(req);
    }

    const accessToken: string = localStorage.getItem('access_token') ?? '';

    if(!accessToken){
      this.authService.logout();
    }


    const clonedRequest = req.clone({
      setHeaders: accessToken ? { Authorization: `Bearer ${accessToken}` } : {}
    });

    return next.handle(clonedRequest).pipe(
      catchError((error: HttpErrorResponse) => {
        if (error.status === 401 && error.error.code === 2) {
          return this.handleTokenRefresh(req, next);
        }

        return throwError(error);
      })
    );
  }

  private handleTokenRefresh(req: HttpRequest<any>, next: HttpHandler): Observable<HttpEvent<any>> {
    const refreshToken: string = localStorage.getItem('refresh_token') ?? '';

    if (!refreshToken) {
      return throwError('No refresh token available');
    }

    return this.authService.refreshToken(refreshToken).pipe(
      switchMap((newTokens: any) => {
        this.authService.saveCredentails(newTokens.data);
        const clonedRequestWithNewToken = req.clone({
          setHeaders: { Authorization: `Bearer ${newTokens.data.accessToken}` }
        });

        return next.handle(clonedRequestWithNewToken);
      }),
      catchError((error) => {
        this.authService.logout();
        return throwError(error);
      })
    );
  }
}
