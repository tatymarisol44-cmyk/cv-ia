import { SOURCE_LABELS, STATUS_LABELS } from '../../lib/capabilities';
import type { ImportCapability, SourceKind } from '../../types/api';

const icons: Readonly<Record<SourceKind, string>> = {
  pdf: 'pdf',
  word_docx: 'docx',
  linkedin_url: 'linkedin',
  linkedin_export: 'linkedin',
};

interface Props { readonly source: ImportCapability }

export function SourceCard({ source }: Props) {
  return (
    <article className="source-card">
      <div className="source-card__top">
        <span className={`source-card__icon source-card__icon--${source.kind}`} aria-hidden="true">
          <img src={`/icons/${icons[source.kind]}.svg`} width="40" height="40" alt="" />
        </span>
        <span className="source-card__tag">{STATUS_LABELS[source.status]}</span>
      </div>
      <h3>{SOURCE_LABELS[source.kind]}</h3>
      <p>{source.description}</p>
    </article>
  );
}
