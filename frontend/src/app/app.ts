import { Component, signal } from '@angular/core';
import { RouterOutlet, RouterLink, RouterLinkActive } from '@angular/router';
import { ScuderiaComponent } from './scuderia/scuderia';
import { SponsorComponent } from './sponsor/sponsor';

@Component({
  selector: 'app-root',
  imports: [RouterOutlet, ScuderiaComponent, SponsorComponent, RouterLink, RouterLinkActive],
  templateUrl: './app.html',
  styleUrl: './app.css'
})
export class App {
  protected readonly title = signal('frontend');
}
