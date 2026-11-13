import { useEffect, useState } from 'react';
import { ResumeDocument } from '../components/organisms/ResumeDocument';
import { demoResume, resumeTemplates } from '../data/demoResume';
import { useTasteMotion } from '../lib/useTasteMotion';

export function LandingPage() {
  const [menuOpen, setMenuOpen] = useState(false);
  useTasteMotion();

  useEffect(() => {
    function onKey(event: KeyboardEvent) {
      if (event.key === 'Escape') {
        setMenuOpen(false);
        document.getElementById('landing-menu-toggle')?.focus();
      }
    }
    function onNavigation(event: MouseEvent) {
      if (event.target instanceof Element && event.target.closest('#landing-navigation a')) {
        setMenuOpen(false);
      }
    }
    document.addEventListener('keydown', onKey);
    document.addEventListener('click', onNavigation);
    return () => {
      document.removeEventListener('keydown', onKey);
      document.removeEventListener('click', onNavigation);
    };
  }, []);

  return <>
    <header className="nav nav--centre landing-nav">
      <div className="wrap nav__bar">
        <a className="skip-link" href="#top">Saltar al contenido</a>
        <a className="brand" href="#top" aria-label="CV IA, inicio">cv<span>ia</span><span className="brand-dot" /></a>
        <nav id="landing-navigation" className={`landing-navigation${menuOpen ? ' is-open' : ''}`} aria-label="Navegación principal">
          <a href="#plantillas">Plantillas</a>
          <a href="#contenido">Contenido</a>
        </nav>
        <a className="btn btn--primary landing-nav__action" href="/studio">Probar plantillas <span aria-hidden="true">↗</span></a>
        <button id="landing-menu-toggle" className="landing-menu" type="button" aria-controls="landing-navigation"
          aria-expanded={menuOpen} onClick={() => setMenuOpen((open) => !open)}>{menuOpen ? 'Cerrar' : 'Menú'}</button>
      </div>
    </header>
    <main id="top" className="landing-main">
      <section className="hero hero--split landing-hero" aria-labelledby="landing-title" data-enter>
        <div className="wrap">
          <div className="hero-text landing-hero__grid">
            <div className="landing-hero__copy">
              <p className="landing-kicker">3 plantillas · Formato A4</p>
              <h1 id="landing-title">Plantillas de CV para profesionales.</h1>
              <p className="hero__lead">Compara estilos, ajusta el color y prepara una versión para imprimir. El contenido se conserva al cambiar de diseño.</p>
              <div className="btn-row"><a className="btn btn--primary" href="/studio">Probar plantillas <span aria-hidden="true">↗</span></a></div>
              <p className="landing-hero__note">Prueba con datos ficticios. La importación de tu CV está en desarrollo.</p>
            </div>
            <div className="landing-hero__visual frame" data-visual>
              <div className="landing-document" data-ui="cv-preview">
                <div className="landing-document__bar"><span>Editorial</span><span>Vista de diseño</span></div>
                <ResumeDocument resume={demoResume} appearance={{ template: 'editorial', accent: 'ink', density: 'compact' }} compactPreview />
              </div>
            </div>
          </div>
        </div>
      </section>
      <section className="section landing-templates" id="plantillas" aria-labelledby="landing-templates-title">
        <div className="wrap">
          <h2 id="landing-templates-title">Tres diseños de CV.</h2>
          <p className="landing-intro">La misma experiencia, con una jerarquía distinta. Abre una plantilla para personalizarla.</p>
          <div className="landing-template-grid">
            {resumeTemplates.map((template) => <a key={template.id} className="landing-template" href={`/studio?template=${template.id}`}>
              <div className="landing-template__preview" data-ui={`cv-${template.id}`}>
                <ResumeDocument resume={demoResume} appearance={{ template: template.id, accent: 'ink', density: 'compact' }} compactPreview />
              </div>
              <div className="landing-template__text"><h3>{template.label}<span aria-hidden="true">↗</span></h3><p>{template.description}</p></div>
            </a>)}
          </div>
        </div>
      </section>
      <section className="section landing-content" id="contenido" data-moment="word-highlight" data-moment-opts='{"heading":"#landing-content-title"}' aria-labelledby="landing-content-title">
        <div className="wrap">
          <h2 id="landing-content-title">Contenido y diseño.</h2>
          <div className="landing-content__grid">
            <div className="landing-content__copy">
              <p>Un cambio de tipografía modifica la presentación. Tus cargos, fechas y habilidades permanecen en el documento.</p>
              <dl className="landing-facts">
                <div><dt>Color y espacio</dt><dd>Grafito, bosque o azul. Espaciado amplio o compacto.</dd></div>
                <div><dt>Impresión</dt><dd>Formato A4 desde el navegador, sin los controles de la página.</dd></div>
                <div><dt>Estado del proyecto</dt><dd>La importación, el guardado del perfil y la adaptación con IA siguen en desarrollo.</dd></div>
              </dl>
            </div>
            <img className="landing-content__photo" src="/images/photo-d183.webp"
              srcSet="/images/photo-d183-500.webp 500w, /images/photo-d183-960.webp 960w, /images/photo-d183.webp 1280w"
              sizes="(max-width: 639px) calc(100vw - 48px), 50vw" width="1280" height="853"
              alt="Cuaderno abierto y lápiz sobre una mesa de madera" loading="lazy" decoding="async"
              data-source="library-057" data-subject="desk" />
          </div>
        </div>
      </section>
    </main>
    <footer className="closing landing-footer" id="proyecto">
      <div className="wrap">
        <div className="landing-close">
          <div className="landing-close__copy">
            <h2>Elige el diseño de tu CV.</h2>
            <p>Esencial, Editorial o Técnico. Compara el mismo perfil en las tres plantillas y ajusta su presentación.</p>
            <a className="btn btn--primary" href="/studio">Probar plantillas <span aria-hidden="true">↗</span></a>
          </div>
          <div className="landing-close__preview" data-ui="cv-closing-preview">
            <ResumeDocument resume={demoResume} appearance={{ template: 'essential', accent: 'blue', density: 'compact' }} />
          </div>
        </div>
        <div className="landing-directory">
          <div><a className="brand" href="#top">cv<span>ia</span><span className="brand-dot" /></a><p>Currículums con inteligencia artificial.<br />Proyecto en desarrollo · 2026.</p></div>
          <nav aria-label="Enlaces del pie"><a href="#plantillas">Plantillas</a><a href="#contenido">Contenido</a><a href="/studio">Estudio de CV</a></nav>
          <div className="landing-credits"><a href="https://commons.wikimedia.org/wiki/File:Tabel_day_1_(Unsplash).jpg" target="_blank" rel="noreferrer">Fotografía vía Wikimedia Commons</a><a href="/licenses/OFL-Geist.txt">Licencias tipográficas</a><p>Jan Kahánek · CC0</p><p>Diseñado con Taste Skill.</p></div>
        </div>
      </div>
    </footer>
  </>;
}
