import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import { plannedSources } from '../../data/plannedSources';
import { SourceCatalog } from './SourceCatalog';

describe('catálogo informativo', () => {
  it('distingue las cuatro modalidades de las tres fuentes y no habilita cargas', () => {
    render(<SourceCatalog capabilities={plannedSources} />);
    expect(screen.getAllByRole('article')).toHaveLength(4);
    expect(screen.getByText('3 fuentes previstas')).not.toBeNull();
    expect(screen.getAllByText('Próximo sprint')).toHaveLength(4);
    expect(screen.queryByRole('button')).toBeNull();
  });

  it('no cuenta fuentes inexistentes', () => {
    render(<SourceCatalog capabilities={[]} />);
    expect(screen.getByText('0 fuentes previstas')).not.toBeNull();
    expect(screen.queryByRole('article')).toBeNull();
  });
});
