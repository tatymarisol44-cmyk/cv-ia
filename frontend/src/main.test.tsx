import { afterEach, expect, it, vi } from 'vitest';

const { renderRoot, createRoot } = vi.hoisted(() => {
  const renderRoot = vi.fn();
  return { renderRoot, createRoot: vi.fn(() => ({ render: renderRoot })) };
});
vi.mock('react-dom/client', () => ({ default: { createRoot } }));

afterEach(() => {
  document.getElementById('root')?.remove();
  vi.resetModules();
  vi.clearAllMocks();
});

it('inicia React dentro del contenedor del proyecto', async () => {
  const root = document.createElement('div');
  root.id = 'root';
  document.body.appendChild(root);
  await import('./main');
  expect(createRoot).toHaveBeenCalledWith(root);
  expect(renderRoot).toHaveBeenCalledOnce();
});

it('informa un HTML de arranque incompleto', async () => {
  document.getElementById('root')?.remove();
  await expect(import('./main')).rejects.toThrow('No se encontró el contenedor #root');
});
