import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { App } from './App';
import { demoResume } from './data/demoResume';
import { api } from './services/api';

afterEach(() => vi.restoreAllMocks());

describe('landing y estudio', () => {
  it('explica el alcance real y enlaza cada plantilla con el estudio', () => {
    render(<App />);
    expect(screen.getByRole('heading', { level: 1 }).textContent).toContain('Plantillas de CV');
    for (const template of ['essential', 'editorial', 'technical']) {
      expect(document.querySelector(`a[href="/studio?template=${template}"]`)).not.toBeNull();
    }
    expect(screen.getByText(/La importación de tu CV está en desarrollo/)).not.toBeNull();
    expect(screen.getByAltText(/Cuaderno abierto/).getAttribute('loading')).toBe('lazy');
  });

  it('permite abrir el menú, cerrarlo con Escape y volver al control de teclado', async () => {
    const user = userEvent.setup();
    render(<App />);
    const toggle = screen.getByRole('button', { name: 'Menú' });
    await user.click(toggle);
    expect(toggle.getAttribute('aria-expanded')).toBe('true');
    fireEvent.keyDown(document, { key: 'ArrowDown' });
    expect(toggle.getAttribute('aria-expanded')).toBe('true');
    await user.keyboard('{Escape}');
    expect(toggle.getAttribute('aria-expanded')).toBe('false');
    expect(document.activeElement).toBe(toggle);
  });

  it('cierra el menú al navegar a una sección sin anular el enlace', async () => {
    const user = userEvent.setup();
    render(<App />);
    await user.click(screen.getByRole('button', { name: 'Menú' }));
    await user.click(document.querySelector<HTMLAnchorElement>('#landing-navigation a') as HTMLAnchorElement);
    expect(screen.getByRole('button', { name: 'Menú' }).getAttribute('aria-expanded')).toBe('false');
  });

  it('personaliza la plantilla enlazada conservando todos los hechos y abre impresión', async () => {
    window.history.replaceState({}, '', '/studio/?template=editorial');
    vi.spyOn(api, 'health').mockResolvedValue({ status: 'ok', service: 'cv-ia-api', version: '0.1.0' });
    const print = vi.spyOn(window, 'print').mockImplementation(() => {});
    const user = userEvent.setup();
    render(<App />);
    await waitFor(() => expect(screen.getByRole('status').textContent).toBe('API conectada'));
    expect((screen.getByRole('radio', { name: /Editorial/ }) as HTMLInputElement).checked).toBe(true);
    await user.click(screen.getByRole('radio', { name: /Técnico/ }));
    await user.click(screen.getByRole('radio', { name: 'Azul' }));
    await user.click(screen.getByRole('radio', { name: 'Compacto' }));
    const cv = screen.getByRole('article', { name: `Currículum de ${demoResume.name}` });
    expect(cv.className).toContain('resume-document--technical');
    expect(cv.className).toContain('resume-document--blue');
    expect(cv.className).toContain('resume-document--compact');
    expect(cv.textContent).toContain(demoResume.experience[0]?.summary);
    await user.click(screen.getByRole('button', { name: /Imprimir CV/ }));
    expect(print).toHaveBeenCalledOnce();
    expect(screen.getByRole('link', { name: 'Volver a la página' }).getAttribute('href')).toBe('/');
  });

  it('mantiene la vista manual cuando la API falla y descarta una plantilla inválida', async () => {
    window.history.replaceState({}, '', '/studio?template=unknown');
    vi.spyOn(api, 'health').mockRejectedValue(new Error('offline'));
    render(<App />);
    await waitFor(() => expect(screen.getByRole('status').textContent).toBe('API sin conexión'));
    expect((screen.getByRole('radio', { name: /Esencial/ }) as HTMLInputElement).checked).toBe(true);
    expect(screen.getByRole('button', { name: /Imprimir CV/ })).not.toBeNull();
  });
});
