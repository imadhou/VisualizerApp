import { NgModule } from '@angular/core';
import { CommonModule } from '@angular/common';
import { NeuralNetworksRoutingModule } from './neural-networks.routing';
import { FullyConnectedModelComponent } from './components/fully-connected/fully-connected-model/fully-connected-model.component';
import { FormsModule, ReactiveFormsModule } from '@angular/forms';  // <-- Add these
import { MatButtonModule } from '@angular/material/button'; // Material button
import { MatInputModule } from '@angular/material/input'; // Material input
import { MatSelectModule } from '@angular/material/select'; // Material select dropdown
import { MatIconModule } from '@angular/material/icon'; // Material icon
import { MatFormFieldModule } from '@angular/material/form-field'; // Material form field
import { CreateFullyConnectedComponent } from './components/fully-connected/create-fully-connected/create-fully-connected.component';
import { VisualizeFullyConnectedComponent } from './components/fully-connected/visualize-fully-connected/visualize-fully-connected.component';

@NgModule({
  declarations: [
    FullyConnectedModelComponent,
    CreateFullyConnectedComponent,
    VisualizeFullyConnectedComponent,
  ],
  imports: [
    CommonModule,
    NeuralNetworksRoutingModule,
    FormsModule,
    ReactiveFormsModule, // Add ReactiveFormsModule
    MatButtonModule, // Add Material Button module
    MatInputModule, // Add Material Input module
    MatSelectModule, // Add Material Select module
    MatIconModule, // Add Material Icons module
    MatFormFieldModule, // Add Material FormField module
    ]
})
export class NeuralNetworksModule {}
