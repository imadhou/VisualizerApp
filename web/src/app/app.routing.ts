import { NgModule } from '@angular/core';
import { RouterModule, Routes } from '@angular/router';

const routes: Routes = [
  {
    path: 'home',
    loadChildren: () => import('./home/home.module').then(m => m.HomeModule)
  },  {
    path: 'neural-networks',
    loadChildren: () => import('./neural-networks/neural-networks.module').then(m => m.NeuralNetworksModule)
  },
  {
    path: 'users',
    loadChildren: () => import('./users/users.module').then(m => m.UsersModlue)
  },
  { path: '', redirectTo: '/home', pathMatch: 'full' },
  { path: '**', redirectTo: 'home' }
];

@NgModule({
  imports: [RouterModule.forRoot(routes)],  // Important: Ensure forRoot is used in root module
  exports: [RouterModule]
})
export class AppRoutingModule {}
