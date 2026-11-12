import { useEffect, useState } from 'react';
import { StatusIndicator } from '../components/atoms/StatusIndicator';
import { ResumeStudio } from '../components/organisms/ResumeStudio';
import { api } from '../services/api';

export function StudioPage() {
  const [state, setState] = useState<'loading' | 'up' | 'down'>('loading');
  useEffect(() => {
    const controller = new AbortController();
    api.health(controller.signal).then(() => setState('up')).catch(() => {
      if (!controller.signal.aborted) setState('down');
    });
    return () => controller.abort();
  }, []);
  return <div className="studio-app">
    <header className="nav"><div className="wrap nav__bar"><a className="skip-link" href="#top">Saltar al contenido</a>
      <a className="brand" href="/" aria-label="CV IA, inicio">cv<span>ia</span><span className="brand-dot" /></a>
      <a className="studio-back" href="/">Volver a la página</a><StatusIndicator state={state} /></div></header>
    <main id="top"><ResumeStudio /></main>
    <footer className="studio-footer"><div className="wrap">Diseño con datos ficticios · Las preferencias se reinician al recargar.</div></footer>
  </div>;
}
