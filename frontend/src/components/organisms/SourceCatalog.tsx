import type { ImportCapability } from '../../types/api';
import { describeSourceCount } from '../../lib/capabilities';
import { SourceCard } from '../molecules/SourceCard';

interface Props { readonly capabilities: readonly ImportCapability[] }

export function SourceCatalog({ capabilities }: Props) {
  return (
    <div className="catalog-section">
      <div className="section-heading">
        <div>
          <span className="text-label">PDF, Word y datos propios de LinkedIn</span>
        </div>
        <span className="source-counter">{describeSourceCount(capabilities)}</span>
      </div>
      <div className="source-grid">
        {capabilities.map((source) => <SourceCard key={source.kind} source={source} />)}
      </div>
      <p className="hint">El enlace de LinkedIn no implica acceso automático al perfil. Solo se importarán datos que el titular comparta por vías autorizadas.</p>
    </div>
  );
}
