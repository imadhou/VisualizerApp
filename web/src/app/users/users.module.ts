import { NgModule } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule, ReactiveFormsModule } from '@angular/forms';  // <-- Add these
import { MatButtonModule } from '@angular/material/button'; // Material button
import { MatInputModule } from '@angular/material/input'; // Material input
import { MatSelectModule } from '@angular/material/select'; // Material select dropdown
import { MatIconModule } from '@angular/material/icon'; // Material icon
import { MatFormFieldModule } from '@angular/material/form-field'; // Material form field
import { RegisterComponent } from './components/register/register.component';
import { LoginComponent } from './components/login/login.component';
import { UsersRoutingModlue } from './users.routing';

@NgModule({
  declarations: [
    RegisterComponent,
    LoginComponent
  ],
  imports: [
    CommonModule,
    UsersRoutingModlue,
    FormsModule,
    ReactiveFormsModule, // Add ReactiveFormsModule
    MatButtonModule, // Add Material Button module
    MatInputModule, // Add Material Input module
    MatSelectModule, // Add Material Select module
    MatIconModule, // Add Material Icons module
    MatFormFieldModule, // Add Material FormField module
    ]
})
export class UsersModlue {}
