import { Routes } from '@angular/router';
import { ScuderiaComponent } from './scuderia/scuderia';
import { SponsorComponent } from './sponsor/sponsor';

export const routes: Routes = [
    {path: 'scuderie', component: ScuderiaComponent},
    {path: 'sponsor', component: SponsorComponent},
    {path: '', redirectTo: '/scuderie', pathMatch: 'full'}
];
