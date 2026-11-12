import type { CapabilityStatus, ImportCapability, SourceKind } from '../types/api';

export const SOURCE_LABELS: Readonly<Record<SourceKind, string>> = {
  pdf: 'PDF',
  word_docx: 'Word',
  linkedin_url: 'Enlace LinkedIn',
  linkedin_export: 'Datos de LinkedIn',
};

export const STATUS_LABELS: Readonly<Record<CapabilityStatus, string>> = {
  planned: 'Próximo sprint',
  limited: 'Disponible con límites',
  available: 'Disponible',
};

export function describeSourceCount(capabilities: readonly ImportCapability[]): string {
  const sources = new Set(capabilities.map((item) => item.kind));
  const hasPdf = sources.has('pdf');
  const hasWord = sources.has('word_docx');
  const hasLinkedIn = sources.has('linkedin_url') || sources.has('linkedin_export');
  const groups = [hasPdf, hasWord, hasLinkedIn].filter(Boolean).length;
  return `${groups} fuentes previstas`;
}
