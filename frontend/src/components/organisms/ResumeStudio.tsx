import { useState } from 'react';
import { demoResume, resumeTemplates } from '../../data/demoResume';
import type { ResumeAccent, ResumeAppearance, ResumeDensity } from '../../types/resume';
import { ResumeDocument } from './ResumeDocument';

export function ResumeStudio() {
  const [appearance, setAppearance] = useState<ResumeAppearance>({
    template: resumeTemplates.find((item) => item.id === new URLSearchParams(window.location.search).get('template'))?.id ?? 'essential',
    accent: 'ink', density: 'comfortable',
  });
  const selectedTemplate = resumeTemplates.find((item) => item.id === appearance.template);
  const colours: readonly { id: ResumeAccent; label: string }[] = [
    { id: 'ink', label: 'Grafito' }, { id: 'forest', label: 'Bosque' }, { id: 'blue', label: 'Azul' },
  ];

  return (
    <section className="section studio-section" id="plantillas" aria-labelledby="templates-title">
      <div className="wrap">
        <div className="studio-heading">
          <div><h2 id="templates-title">Plantillas de currículum.</h2>
            <p>Compara tres diseños con el mismo contenido. Ajusta la tipografía, el color y el espacio.</p></div>
          <span className="text-label">Diseño con datos ficticios</span>
        </div>
        <div className="studio-layout">
          <aside className="studio-controls" data-ui="resume-controls" aria-label="Personalizar el diseño del CV">
            <fieldset className="template-options">
              <legend>Elige una plantilla</legend>
              {resumeTemplates.map((template, index) => (
                <label className={`template-option${appearance.template === template.id ? ' is-selected' : ''}`} key={template.id}>
                  <input type="radio" name="template" value={template.id} checked={appearance.template === template.id}
                    onChange={() => setAppearance((current) => ({ ...current, template: template.id }))} />
                  <span className={`template-glyph template-glyph--${template.id}`} aria-hidden="true">Aa</span>
                  <span className="template-option__copy"><strong>{template.label}</strong><span>{template.detail}</span></span>
                  <span className="template-option__number" aria-hidden="true">0{index + 1}</span>
                </label>
              ))}
            </fieldset>
            <fieldset className="accent-options">
              <legend>Color de los encabezados</legend>
              <div>{colours.map((colour) => (
                <label className="accent-option" key={colour.id}>
                  <input type="radio" name="accent" value={colour.id} checked={appearance.accent === colour.id}
                    onChange={() => setAppearance((current) => ({ ...current, accent: colour.id }))} />
                  <span className={`colour-swatch colour-swatch--${colour.id}`} aria-hidden="true" />
                  <span>{colour.label}</span>
                </label>
              ))}</div>
            </fieldset>
            <fieldset className="density-options">
              <legend>Espacio entre secciones</legend>
              <div>{([{ id: 'comfortable', label: 'Amplio' }, { id: 'compact', label: 'Compacto' }] as const).map((option: { id: ResumeDensity; label: string }) => (
                <label key={option.id}><input type="radio" name="density" checked={appearance.density === option.id}
                  onChange={() => setAppearance((current) => ({ ...current, density: option.id }))} /><span>{option.label}</span></label>
              ))}</div>
            </fieldset>
            <button className="btn btn--primary print-button" type="button" onClick={() => window.print()}>
              Imprimir CV <span aria-hidden="true">↗</span>
            </button>
            <p className="studio-help">En el diálogo de impresión puedes elegir «Guardar como PDF». Desactiva los encabezados y pies del navegador.</p>
            <p className="studio-help">La importación de documentos y el guardado del perfil todavía están en desarrollo.</p>
          </aside>
          <div className="document-stage" data-visual data-ui="resume-document">
            <div className="document-stage__bar"><span aria-live="polite">{selectedTemplate?.label ?? 'Esencial'}</span><span>A4 · 210 × 297 mm</span></div>
            <div className="print-target"><ResumeDocument resume={demoResume} appearance={appearance} /></div>
          </div>
        </div>
        <div className="studio-principles">
          <div><span className="text-label">01 / Contenido</span><p>Las variantes conservan los mismos datos profesionales.</p></div>
          <div><span className="text-label">02 / Lectura</span><p>Una columna, títulos de sección y texto seleccionable.</p></div>
          <div><span className="text-label">03 / Impresión</span><p>El documento se imprime sin los controles de la página.</p></div>
        </div>
      </div>
    </section>
  );
}
