import type { ImportCapability } from '../types/api';

// A readable roadmap when the API is offline; these entries never enable uploads.
export const plannedSources: ImportCapability[] = [
  { kind: 'pdf', title: 'PDF', description: 'Texto y páginas del documento, con revisión de la extracción.', status: 'planned', sprint: 1 },
  { kind: 'word_docx', title: 'Word', description: 'Párrafos y tablas de archivos .docx aportados por ti.', status: 'planned', sprint: 1 },
  { kind: 'linkedin_url', title: 'Enlace de LinkedIn', description: 'Referencia a tu perfil. El enlace por sí solo no permite extraerlo.', status: 'planned', sprint: 1 },
  { kind: 'linkedin_export', title: 'Datos de LinkedIn', description: 'Información profesional descargada por el titular de la cuenta.', status: 'planned', sprint: 1 },
];
