import { describe, expect, it } from 'vitest';
import { describeSourceCount, SOURCE_LABELS } from './capabilities';

const planned = {
  title: 'Próximamente',
  description: 'Sprint 1',
  status: 'planned' as const,
  sprint: 1,
};

describe('normalización del catálogo de fuentes', () => {
  it('agrupa enlace y exportación de LinkedIn como una sola fuente conceptual', () => {
    expect(describeSourceCount([
      { ...planned, kind: 'pdf' },
      { ...planned, kind: 'word_docx' },
      { ...planned, kind: 'linkedin_url' },
      { ...planned, kind: 'linkedin_export' },
    ])).toBe('3 fuentes previstas');
  });

  it('no inventa fuentes si el API devuelve ninguna', () => {
    expect(describeSourceCount([])).toBe('0 fuentes previstas');
  });

  it('muestra un nombre humano para cada fuente', () => {
    expect(SOURCE_LABELS.linkedin_export).toBe('Datos de LinkedIn');
  });
});
