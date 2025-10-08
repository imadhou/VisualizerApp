// login.component.ts

import { Component, OnInit } from '@angular/core';
import { FormBuilder, FormGroup, Validators } from '@angular/forms';
import { Router } from '@angular/router';
import { AuthService } from '../../services/auth.service';
import { UserEntity } from '../../models/user-entity';

@Component({
  standalone: false,
  selector: 'app-login',
  templateUrl: './login.component.html',
  styleUrls: ['./login.component.scss']
})
export class LoginComponent implements OnInit {

  loginForm!: FormGroup;

  constructor(
    private fb: FormBuilder,
    private router: Router,
    private authSerivce: AuthService,
  ) { }

  ngOnInit(): void {
    this.loginForm = this.fb.group({
      email: ['', [Validators.required]],
      password: ['', [Validators.required]],
    });
  }

  onSubmit(): void {
    if (this.loginForm.valid) {
      const user = new UserEntity();
      user.email = this.loginForm.value.email;
      user.password = this.loginForm.value.password;

      this.authSerivce.login(user).subscribe({
        next: key => {
          this.authSerivce.saveCredentails(key.data)
          this.authSerivce.isLoggedInSubject.next(true);
          this.router.navigate(['/home']);
        },
        error: err=>{
          console.log(err)
        }
      })
    }
  }
}
