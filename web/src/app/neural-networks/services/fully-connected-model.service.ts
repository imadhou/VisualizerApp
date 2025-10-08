import { Injectable } from '@angular/core';
import { environment } from '../../../../environnement';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { FullyConnectedModelEntity } from '../models/fully-connected-model-entity';
import { ApiResponse } from '../models/api-response-entity';

@Injectable({
  providedIn: 'root'
})
export class FullyConnectedModelService {

  private apiUrl = environment.API_PATH + "/models";

  constructor(private http: HttpClient) {}

  getFullyConnectedModel$(modelName: string): Observable<ApiResponse<FullyConnectedModelEntity>> {
    return this.http.get<ApiResponse<FullyConnectedModelEntity>>(`${this.apiUrl}/${modelName}`);
  }

  addFullyConnectedModel$(data: FullyConnectedModelEntity, userId: number, modelName: string): Observable<ApiResponse<FullyConnectedModelEntity>> {
    return this.http.post<ApiResponse<FullyConnectedModelEntity>>(`${this.apiUrl}/${modelName}`, data);
  }

}
