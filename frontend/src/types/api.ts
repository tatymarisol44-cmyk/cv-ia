export type SourceKind = 'pdf' | 'word_docx' | 'linkedin_url' | 'linkedin_export';
export type CapabilityStatus = 'planned' | 'limited' | 'available';

export interface ImportCapability {
  readonly kind: SourceKind;
  readonly title: string;
  readonly description: string;
  readonly status: CapabilityStatus;
  readonly sprint: number;
}

export interface CapabilitiesResponse {
  readonly capabilities: ImportCapability[];
  readonly note: string;
}

export interface HealthResponse {
  readonly status: string;
  readonly service: string;
  readonly version: string;
}
