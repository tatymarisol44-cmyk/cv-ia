import type { ResumeAppearance, ResumeData } from '../../types/resume';

interface Props {
  readonly resume: ResumeData;
  readonly appearance: ResumeAppearance;
  readonly compactPreview?: boolean;
}

function monthLabel(value: string): string {
  const [year, month] = value.split('-').map(Number);
  if (!year || !month || month < 1 || month > 12) return value;
  return new Intl.DateTimeFormat('es', { month: 'short', year: 'numeric', timeZone: 'UTC' })
    .format(new Date(Date.UTC(year, month - 1, 1)));
}

export function ResumeDocument({ resume, appearance, compactPreview = false }: Props) {
  return (
    <article
      className={`resume-document resume-document--${appearance.template} resume-document--${appearance.accent} resume-document--${appearance.density}${compactPreview ? ' resume-document--preview' : ''}`}
      aria-label={`Currículum de ${resume.name}`}
    >
      <header className="resume-document__header">
        <p className="resume-document__name">{resume.name}</p>
        {resume.experience[0] && <p className="resume-document__role">{resume.experience[0].role}</p>}
        <p className="resume-document__location">{resume.city}</p>
      </header>
      {!compactPreview && <section className="resume-document__section" aria-label="Experiencia profesional">
        <h3>Experiencia profesional</h3>
        {resume.experience.map((item) => (
          <div className="resume-document__entry" key={`${item.company}-${item.start}`}>
            <div className="resume-document__entry-head">
              <h4>{item.role}</h4>
              <p className="resume-document__date">{monthLabel(item.start)} — {monthLabel(item.end)}</p>
            </div>
            <p className="resume-document__company">{item.company}</p>
            <p className="resume-document__summary">{item.summary}</p>
          </div>
        ))}
      </section>}
      <section className="resume-document__section" aria-label="Habilidades">
        <h3>Habilidades</h3>
        <ul className="resume-document__skills">
          {resume.skills.map((skill) => <li key={skill}>{skill}</li>)}
        </ul>
      </section>
      {resume.synthetic && <p className="resume-document__notice">Documento de demostración · Datos ficticios</p>}
    </article>
  );
}
