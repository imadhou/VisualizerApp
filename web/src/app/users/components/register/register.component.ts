// register.component.ts

import { Component, OnInit } from '@angular/core';
import { FormBuilder, FormGroup, Validators } from '@angular/forms';
import { Router } from '@angular/router';
import { UserEntity } from '../../models/user-entity';
import { AuthService } from '../../services/auth.service';

@Component({
  standalone: false,
  selector: 'app-register',
  templateUrl: './register.component.html',
  styleUrls: ['./register.component.scss']
})
export class RegisterComponent implements OnInit {

  registerForm!: FormGroup;

  constructor(
    private fb: FormBuilder,
    private router: Router,
    private authSerivce: AuthService,
  ) { }

  ngOnInit(): void {
    this.registerForm = this.fb.group({
      email: ['', [Validators.required]],
      password: ['', [Validators.required]],
    });
  }

onSubmit(): void {
    if (this.registerForm.valid) {
      const user = new UserEntity();
      user.email = this.registerForm.value.email;
      user.password = this.registerForm.value.password;

      this.authSerivce.register(user).subscribe({
        next: key => {
          this.authSerivce.saveCredentails(key.data)
          this.authSerivce.isLoggedInSubject.next(true);
          this.router.navigate(['/home']);
        },
        error: err=>{
          console.log("err")
        }
      })
    }
  }
}
