import { LandingPage } from './pages/LandingPage';
import { StudioPage } from './pages/StudioPage';

export function App() {
  return window.location.pathname.replace(/\/$/, '') === '/studio' ? <StudioPage /> : <LandingPage />;
}
