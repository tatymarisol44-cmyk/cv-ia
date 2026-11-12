import fixture from '../../../docs/fixtures/sample-cv-synthetic.json';
import type { ResumeData, ResumeTemplate } from '../types/resume';

// A single source for the existing synthetic fixture. No candidate facts are generated.
export const demoResume: ResumeData = {
  name: fixture.candidate.full_name,
  city: fixture.candidate.city,
  experience: fixture.work_experience,
  skills: fixture.skills,
  synthetic: true,
};

export const resumeTemplates: readonly {
  id: ResumeTemplate;
  label: string;
  description: string;
  detail: string;
}[] = [
  { id: 'essential', label: 'Esencial', description: 'Jerarquía clara y tipografía sans serif.', detail: 'Lectura directa' },
  { id: 'editorial', label: 'Editorial', description: 'Tipografía serif y espacio entre secciones.', detail: 'Énfasis en el nombre' },
  { id: 'technical', label: 'Técnico', description: 'Encabezados monoespaciados y estructura compacta.', detail: 'Orden por secciones' },
];
