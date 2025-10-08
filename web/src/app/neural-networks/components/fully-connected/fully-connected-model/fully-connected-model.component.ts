import { Component, OnInit, signal } from '@angular/core';
import { FullyConnectedModelEntity } from '../../../models/fully-connected-model-entity';
import { FullyConnectedModelService } from '../../../services/fully-connected-model.service';
import { ApiResponse } from '../../../models/api-response-entity';

@Component({
  selector: 'app-fully-connected-model',
  templateUrl: './fully-connected-model.component.html',
  styleUrls: ['./fully-connected-model.component.scss'],
  standalone: false
})
export class FullyConnectedModelComponent implements OnInit {

  networkSignal = signal<FullyConnectedModelEntity | undefined>(undefined);
  constructor(
    private fullyConnectedModelService: FullyConnectedModelService,
  ) { }


  ngOnInit() {
    this.fullyConnectedModelService.getFullyConnectedModel$("fcnn").subscribe({
      next: (response: ApiResponse<FullyConnectedModelEntity>) => {
        this.networkSignal.set(response.data);
      },
      error:(err)=>{
        console.log(err)
      }
    });
  }

  creationDataChanges(event: FullyConnectedModelEntity){
    //this.networkSignal.set(event)
  }

}
