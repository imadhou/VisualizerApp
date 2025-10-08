import { NgModule } from '@angular/core';
import { RouterModule, Routes } from '@angular/router';
import { FullyConnectedModelComponent } from './components/fully-connected/fully-connected-model/fully-connected-model.component';

const routes: Routes = [
  { path: 'fully-connected', component: FullyConnectedModelComponent }
];

@NgModule({
  imports: [RouterModule.forChild(routes)],
  exports: [RouterModule]
})
export class NeuralNetworksRoutingModule {}
