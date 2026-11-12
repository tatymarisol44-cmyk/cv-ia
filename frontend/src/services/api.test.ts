import { afterEach, describe, expect, it, vi } from 'vitest';
import { api } from './api';

afterEach(() => vi.unstubAllGlobals());

describe('cliente API', () => {
  it('consulta health con señal de cancelación y acepta JSON', async () => {
    const fetch = vi.fn().mockResolvedValue(new Response(JSON.stringify({ status: 'ok' })));
    vi.stubGlobal('fetch', fetch);
    const controller = new AbortController();
    expect(await api.health(controller.signal)).toEqual({ status: 'ok' });
    expect(fetch).toHaveBeenCalledWith(expect.stringMatching(/\/health$/), expect.objectContaining({ signal: controller.signal }));
  });

  it('consulta el catálogo versionado', async () => {
    const fetch = vi.fn().mockResolvedValue(new Response(JSON.stringify({ capabilities: [] })));
    vi.stubGlobal('fetch', fetch);
    expect(await api.importCapabilities()).toEqual({ capabilities: [] });
    expect(fetch).toHaveBeenCalledWith(expect.stringContaining('/api/v1/meta/import-capabilities'), expect.any(Object));
  });

  it('informa errores HTTP sin inventar una respuesta válida', async () => {
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue(new Response('{}', { status: 503 })));
    await expect(api.health()).rejects.toThrow('Error HTTP 503');
  });
});
