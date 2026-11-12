import { renderToStaticMarkup } from 'react-dom/server';
import { describe, expect, it } from 'vitest';
import { demoResume, resumeTemplates } from '../../data/demoResume';
import type { ResumeData } from '../../types/resume';
import { ResumeDocument } from './ResumeDocument';

describe('ResumeDocument', () => {
  it.each(resumeTemplates)('conserva los hechos en $label', ({ id }) => {
    const html = renderToStaticMarkup(<ResumeDocument resume={demoResume}
      appearance={{ template: id, accent: 'forest', density: 'compact' }} />);
    expect(html).toContain(demoResume.name);
    for (const experience of demoResume.experience) {
      expect(html).toContain(experience.company);
      expect(html).toContain(experience.role);
      expect(html).toContain(experience.summary);
    }
    for (const skill of demoResume.skills) expect(html).toContain(skill);
    expect(html).toContain('Datos ficticios');
    expect(html).not.toContain('Certificaciones');
    expect(html).not.toContain('Educación');
    expect(html).toContain('feb 2023');
    expect(html).toContain('jun 2025');
  });

  it('muestra texto hostil como texto sin interpretar HTML', () => {
    const resume: ResumeData = { ...demoResume, name: '<script>alert(1)</script>' };
    const html = renderToStaticMarkup(<ResumeDocument resume={resume}
      appearance={{ template: 'essential', accent: 'ink', density: 'comfortable' }} />);
    expect(html).not.toContain('<script>');
    expect(html).toContain('&lt;script&gt;');
  });

  it('permite un perfil sin experiencia sin inventar un cargo', () => {
    const resume: ResumeData = { ...demoResume, experience: [], skills: [] };
    const html = renderToStaticMarkup(<ResumeDocument resume={resume}
      appearance={{ template: 'editorial', accent: 'blue', density: 'comfortable' }} />);
    expect(html).toContain(resume.name);
    expect(html).not.toContain('Analista de datos');
    expect(html).not.toContain('undefined');
  });
});
