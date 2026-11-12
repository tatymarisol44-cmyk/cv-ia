export type ResumeTemplate = 'essential' | 'editorial' | 'technical';
export type ResumeAccent = 'ink' | 'forest' | 'blue';
export type ResumeDensity = 'comfortable' | 'compact';

export interface ResumeData {
  readonly name: string;
  readonly city: string;
  readonly experience: readonly {
    readonly company: string;
    readonly role: string;
    readonly start: string;
    readonly end: string;
    readonly summary: string;
  }[];
  readonly skills: readonly string[];
  readonly synthetic: boolean;
}

export interface ResumeAppearance {
  readonly template: ResumeTemplate;
  readonly accent: ResumeAccent;
  readonly density: ResumeDensity;
}
